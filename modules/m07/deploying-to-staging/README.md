# Deploying to Staging

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Deploy an image by digest to a disposable staging and record what is running

## Prerequisites

[Environments and Approval](../environments-and-approval/README.md), with the environments `staging` and `production`, and `image.yml` publishing from `main`, as in [Tags, Digests and Labels](../../m05/tags-digests-and-labels/README.md).

## Concepts

Staging is the place where a version runs before production, with the same image and another configuration. A good deployment to staging answers two questions, today and in three months.

**Which image?** The job that publishes knows the digest, so it gives the full name, `ghcr.io/ana/stockline-practice@sha256:...`, as an output. The next job receives it, and nobody copies anything. With the tag `main`, another push could change the image between the two jobs.

**What is running?** Ask the container, not the workflow. What the file asked for and what is running can be different, and only the second one matters when something breaks. Record three things:

- the digest, which says exactly which image it is;
- the version, which people understand;
- the commit, from the label `revision`, which leads to the code.

GitHub also keeps its own record. A job with `environment` creates a deployment, and the page [Deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/view-deployment-history) of the repository lists them. That record has the commit of the run and does not know your digest, so you need both.

## Examples

On a new branch, change `image.yml` in three places. First, the job `publish` receives an output, before its `steps`:

```yaml
    outputs:
      image: ${{ steps.digest.outputs.image }}
```

Second, its last step receives an `id` and one more line at the end:

```yaml
      - name: Move the tag main and record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

Third, a new job at the end of the file:

```yaml
  staging:
    needs: publish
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
      STOCKLINE_IMAGE: ${{ needs.publish.outputs.image }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the image to run
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record what is running
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in staging" >> "$GITHUB_STEP_SUMMARY"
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

The checkout is here for `compose.yaml`, not to build. `packages: read` is enough to download the image. This staging is a container inside the runner: it exists for some seconds, starts with an empty stock and has no address on the internet.

## Expected results

The workflow ran with act and a registry on our own machine, with its address in place of `ghcr.io` and copies in place of the artifact. This is the summary of the job, with the long numbers shortened:

```text
### Running in staging
- Image: 127.0.0.1:5007/ana/stockline-practice@sha256:e30044e294ba...
- Commit: a9b82ce498d3...
- Version: {"version": "0.2.0"}
```

The digest is the one that `publish` wrote in its own summary. Compare the two in your run, and then look for the deployment in the page Deployments, which act does not have.

## Common errors

Putting `STOCKLINE_IMAGE` only in the step that starts: `docker compose down` reads the same file, needs the variable too, and the cleanup fails. Giving the environment a `url` with `127.0.0.1`: the link opens the computer of who clicks, not the runner. Building the image again in this job because "the code is already here": staging would approve an image that nobody published.

## Safety

The job that deploys can only read. If it also had `packages: write`, an error in it could replace the image that it is supposed to test. Never copy real data of production to staging: more people and more programs see it there.

## Guided activity

`practice/m07/deploying-to-staging/start/image.yml` also deploys, and it is green on most days. In the folder of the guide:

```bash
python practice/check.py m07/deploying-to-staging
```

```text
Checking practice/m07/deploying-to-staging/start/image.yml
problem: missing command: docker compose up --detach --wait --wait-timeout 60
problem: jobs.publish.outputs.image: expected ${{ steps.digest.outputs.image }}, found (nothing)
problem: jobs.staging.permissions: expected {"contents": "read", "packages": "read"}, found {"contents": "read", "packages": "write"}
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.staging.env.STOCKLINE_IMAGE: expected ${{ needs.publish.outputs.image }}, found ghcr.io/ana/stockline-practice:main
problem: jobs.staging.steps.5.if: expected always(), found (nothing)
Result: 6 problem(s).
```

1. Two changes reach `main`, one minute apart. Describe how the staging of the first can test the image of the second. What does the page of the run say?
2. Without `--wait`, which step becomes red when the program takes five seconds to start?
3. In which place of GitHub does this deployment not appear?

Repair the file and compare with the [answer](../answers/README.md#deploying-to-staging).

## Summary

The job that publishes hands the digest to the job that deploys. Start that exact image, wait until it is healthy, ask the container what is running, record digest, version and commit, and clean.

## Navigation

[Guide](../../../README.md) · [Previous: Environments and Approval](../environments-and-approval/README.md) · [Next: Checks After Deployment](../checks-after-deployment/README.md)
