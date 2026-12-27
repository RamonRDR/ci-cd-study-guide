# Versioned Image: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`versioned-image.yml`](../../../practice/m09/versioned-image/answer/versioned-image.yml)

```yaml
name: Versioned image
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    outputs:
      version: ${{ steps.source.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the only image of this run
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:candidate --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
      - name: Start it and wait until it is healthy
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:candidate
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Try one real operation
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
      - name: Save the tested image
        run: docker save --output image.tar stockline:candidate
      - name: Keep the tested image
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: image
          path: image.tar
          if-no-files-found: error
          retention-days: 1

  publish:
    needs: image
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: write
    outputs:
      image: ${{ steps.push.outputs.image }}
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose a name that no other run can have
        id: name
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$VERSION-${GITHUB_SHA::12}-$GITHUB_RUN_NUMBER.$GITHUB_RUN_ATTEMPT" >> "$GITHUB_OUTPUT"
      - name: Take the tested image
        run: docker load --input image.tar
      - name: Publish it and keep its digest
        id: push
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag stockline:candidate "$IMAGE"
          docker push "$IMAGE"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"

  trace:
    needs: [image, publish]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: read
    env:
      IMAGE: ${{ needs.publish.outputs.image }}
      VERSION: ${{ needs.image.outputs.version }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Run what was published
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 "$IMAGE"
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Go from the container back to the commit
        run: |
          image="$(docker inspect --format '{{.Config.Image}}' stockline)"
          label="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}}' stockline)"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' stockline)"
          answer="$(curl -sS -f http://127.0.0.1:8090/version)"
          [[ "$image" == *@sha256:* ]]
          echo "| Question to the container | Answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which image? | $image |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the label? | $label |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the program? | $answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which commit? | $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/commit/$commit |" >> "$GITHUB_STEP_SUMMARY"
          test "$answer" = "{\"version\": \"$VERSION\"}"
          test "$label $commit" = "$VERSION $GITHUB_SHA"
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

## Verification

```bash
python practice/check.py m09/versioned-image --answer
```

```text
Checking practice/m09/versioned-image/answer/versioned-image.yml
Result: no problem found.
```

The three jobs ran with act and a registry on our own machine, with its address in place of `ghcr.io` and a copy to a folder in place of the artifact. This is the table of `trace`, with the long numbers shortened:

```text
| Which image? | 127.0.0.1:5009/ana/stockline-practice@sha256:03a2e223... |
| Which version, by the label? | 0.2.0 |
| Which version, by the program? | {"version": "0.2.0"} |
| Which commit? | https://github.com/ana/stockline-practice/commit/ad34075b... |
```

## Decisions

- **Where each answer comes from.** The start file filled the row of the commit with `$GITHUB_SHA`. That is the commit of the run, not of the image. When we ran it, the three jobs were green and the table showed a perfect commit, while the label of the image said `unknown`. Now the value comes from the label, and only the last line compares it with the run.
- **The digest has its own test.** `[[ "$image" == *@sha256:* ]]` stops the job if somebody changes the output back to a tag. The tag is for people, the digest is for machines.
- **A tag that cannot be repeated.** We first thought of asking the registry if `0.2.0` already exists. But "it does not exist" and "I could not ask" are both errors, and two runs can ask at the same moment. The number of the run and of the attempt avoids the question, and also leads to the log.
- **A separate job for `trace`.** It starts on a clean machine, without the code and without the local image. If the published image were incomplete or private to its creator, only a job like this would notice.

For the test of the two hours, two commands are enough. Put the name or number of your container and then the commit that you receive:

```bash
docker inspect --format '{{json .Config.Labels}}' CONTAINER
git show COMMIT
```

## What was left out

The image is not signed, and the version still says `0.2.0` in all the images until someone raises it: that decision belongs to a release. `trace` runs after the publication, so a bad image stays in the registry, without being used. Deleting it automatically would need a permission that we prefer not to give.

## Extensions

1. It can exist for a demonstration, if no deployment and no document for production uses it. Write that beside the command. If you cannot guarantee it, offer the full name of the last release instead.
2. First list what is running and the previous version of each environment, by digest: those stay, and so do the images of releases. Delete old images of ordinary commits, a few at a time. A tag that looks old can point to the digest that production uses.
3. A signed attestation, checked with the name of the repository and of the workflow, as in [Provenance Attestations](../../../modules/m05/provenance-attestations/README.md). A label is a statement of who built; an attestation is a statement that others can verify.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
