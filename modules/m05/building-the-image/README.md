# Building the Image

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build and test the Stockline image in the pipeline before publishing it

## Prerequisites

[Reproducible Builds](../reproducible-builds/README.md). Docker is optional: the job runs on GitHub, and only the test on your own machine needs it.

## Concepts

The package `stockline.pyz` still needs a machine with Python. An image carries everything: a small Linux, Python, the libraries and the program. A container is an image that is running. The recipe is the file `Dockerfile`, which came with Stockline.

An image that was built is not an image that works. Before publishing, the pipeline asks four questions:

1. **Does it build?** `docker build` ends with code 0.
2. **Is it healthy?** The `Dockerfile` has a `HEALTHCHECK`, a command that Docker repeats inside the container. It asks the API for `/health`.
3. **Can someone outside reach it?** A request from the runner goes through the published port.
4. **Is it the right version?** The answer of `/version` must be the one of the code.

The `Dockerfile` also receives two values, `VERSION` and `REVISION`, by `--build-arg`, and writes them in the image as labels. A later lesson uses them.

## Examples

Create `.github/workflows/image.yml` on a new branch and open a pull request:

```yaml
name: Image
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
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the image
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
      - name: Start it
        run: docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:test
      - name: Wait until it is healthy
        run: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Ask for the version
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

`timeout 60` limits the wait: the question repeats each second, and the step gives up after one minute. The address `127.0.0.1` before the port keeps the container closed to other machines. The last step runs also after a failure.

## Expected results

The job was run with act and a real Docker. After the lines of the build:

```text
healthy
{"version": "0.2.0"}
stockline
```

The last line is the name of the container that was removed. The step of the log does not appear, because nothing failed. The health took about five seconds, which is the interval between two questions in the `Dockerfile`.

## Common errors

Waiting with `sleep 10`: it is too long on a good day and too short on a bad one. Showing the version without comparing it: a person must read the log to see the error. Forgetting to remove the container: GitHub discards the machine, but on your own machine the next run stops with "The container name is already in use".

## Safety

Never pass a password by `--build-arg`: it can stay in the history of the image, and whoever downloads the image can read it. The file `.dockerignore` of Stockline leaves everything out except the code and the list of packages, so a forgotten `.env` does not enter the image. This job runs code of a pull request, so it only reads and publishes nothing.

## Guided activity

Part one. Someone changes `STOCKLINE_HOST=0.0.0.0` to `STOCKLINE_HOST=127.0.0.1` in the `Dockerfile`, because "it is safer". Without running anything, say which step of the example fails, and which steps after it still run.

Part two. In the folder of the guide:

```bash
python practice/check.py m05/building-the-image
```

```text
Checking practice/m05/building-the-image/start/image.yml
problem: missing command: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
problem: missing command: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
problem: missing command: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
problem: jobs.image.steps.7.if: expected always(), found (nothing)
Result: 4 problem(s).
```

The start file is green with the Stockline of today. For each of the four problems, describe a day on which it causes harm. Repair the file and compare with the [answer](../answers/README.md#building-the-image).

## Summary

Build, wait for the health with a limit, ask from outside, compare the version, show the log if something failed, and always clean. Only an image that passed all this deserves to be published.

## Navigation

[Guide](../../../README.md) · [Previous: Reproducible Builds](../reproducible-builds/README.md) · [Next: Publishing to a Registry](../publishing-to-a-registry/README.md)
