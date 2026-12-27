# Controlled Deployment: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`deploy.yml`](../../../practice/m09/controlled-deployment/answer/deploy.yml)

```yaml
name: Deploy
run-name: Deploy ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the published image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.1
        type: string
        required: true

permissions:
  contents: read

jobs:
  request:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    outputs:
      image: ${{ steps.image.outputs.image }}
    steps:
      - name: Refuse a request with another form
        env:
          DIGEST: ${{ inputs.digest }}
          VERSION: ${{ inputs.version }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ && "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"

  staging:
    needs: request
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: staging
    concurrency:
      group: stockline-staging
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Rehearse the way back
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: The delivery must still be there
        run: |
          curl -sS -f http://127.0.0.1:8090/stock | grep -F '"BOLT-M8": 10'
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes

  production:
    needs: [request, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        id: new
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Go back if the new version is not good
        if: failure() && steps.new.outcome != 'skipped'
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
          echo "- Image: $image" >> "$GITHUB_STEP_SUMMARY"
          echo "- Commit: $commit" >> "$GITHUB_STEP_SUMMARY"
          echo "- Version: $version" >> "$GITHUB_STEP_SUMMARY"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

[`rollback.yml`](../../../practice/m09/controlled-deployment/answer/rollback.yml)

```yaml
name: Rollback
run-name: Roll back production
on:
  workflow_dispatch:
    inputs:
      reason:
        description: What the users see, in one sentence
        type: string
        required: true

permissions:
  contents: read

jobs:
  production:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ vars.PREVIOUS_IMAGE }}
      VERSION: ${{ vars.PREVIOUS_VERSION }}
    steps:
      - name: The previous image must have a digest
        run: |
          [[ "$STOCKLINE_IMAGE" =~ @sha256:[0-9a-f]{64}$ ]]
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the previous version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Write the reason
        env:
          REASON: ${{ inputs.reason }}
        run: echo "Rolled back by $GITHUB_ACTOR. Reason - $REASON" >> "$GITHUB_STEP_SUMMARY"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
          echo "- Image: $image" >> "$GITHUB_STEP_SUMMARY"
          echo "- Commit: $commit" >> "$GITHUB_STEP_SUMMARY"
          echo "- Version: $version" >> "$GITHUB_STEP_SUMMARY"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

## Verification

```bash
python practice/check.py m09/controlled-deployment --answer
```

```text
Checking practice/m09/controlled-deployment/answer/deploy.yml, practice/m09/controlled-deployment/answer/rollback.yml
Result: no problem found.
```

We ran the files with act, Compose and a registry on our own machine in place of `ghcr.io`. act knows neither approvals, environments nor concurrency, so those parts come from the documentation and your own run must show them. We gave it the variables by hand.

| Case | Result |
|---|---|
| Good version | Green, and after the rehearsal the stock was still 10 bolts |
| Digest typed as `main` | Red in `request`, nothing else started |
| Bad version | Red in `staging`, `production` did not start |
| Bad version, only `production` | Went back in 6.4 seconds, the summary says 0.2.0, the job is red |
| The same with the start file | Red, and the bad 0.2.1 stayed |
| `rollback.yml` | Green, with the reason in the summary |

This is what stopped the bad version. It was healthy and had the right number:

```text
deployment refused: the movement of -1 unit was refused: 409 {'error': 'only 1 in stock'}
```

## Decisions

- **A rehearsal that only starts is no rehearsal.** The start file changed `VERSION` but not the image, so it "went back" to the new version and printed a happy message. And it looked for the name BOLT-M8, which is there even with a stock of zero.
- **`failure() && steps.new.outcome != 'skipped'`.** On that Friday the step of the new version was a success, and the check after it failed. A condition that looks only at the first step never returns. And without `failure()`, GitHub adds `success()` by itself, so the step does not run after a failure. The second half avoids a "return" when production was never touched.
- **Red after a good return.** The users are safe, but the deployment that somebody asked for did not happen. A green run would hide that.
- **A button without a digest.** We rejected a field for the image: at night, people copy the wrong line. The price is that the variables must be true.
- **Two files, one group.** The group `stockline-production` belongs to the place, not to the workflow. A rollback waits for a deployment that is running, and does not cut it halfway.

## What was left out

There is no real server, no gradual deployment and no alarm hours later. The automatic return leaves one trace: when the check stops halfway, one unit of its invented product `DEPLOY-CHECK` can stay in the stock. We saw it, and we accept it, because no customer buys that product. The rollback also waits for the approval of `production`; more than one person must be able to give it.

## Extensions

1. The rollback puts a version that is older than the one you expect, and it is green. The next deployment also starts from the wrong "today". Compare `CURRENT_IMAGE` with the last summary before you approve. Do not give the pipeline a powerful token only to save this minute; a real server can say what it is running.
2. "Rehearse the way back" or the step after it, in staging: the old code meets the data of the new one. Do not deploy. Divide the change in steps that both versions can read, as in [Database Changes](../../../modules/m07/database-changes/README.md).
3. After. The person then approves with evidence: the version worked and the return worked. It is still one click. An approval before staging only says that somebody was awake.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
