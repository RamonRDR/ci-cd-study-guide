# Tags, Digests and Labels

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Trace an image back to its commit and refer to it by digest

## Prerequisites

[Publishing to a Registry](../publishing-to-a-registry/README.md). For the activity, Docker on your machine; without it, you can answer by reading.

## Concepts

A user reports an error in production. The first question is which code is running there. Three names of an image help, and each one promises something different:

| | Example | Can it change? | Use it to |
|---|---|---|---|
| Tag | `:main`, `:0.2.0` | Yes, a push moves it to another image | Find an image easily |
| Digest | `@sha256:...` | No, it is calculated from the content | Say exactly which image to run |
| Label | `org.opencontainers.image.revision` | No, it is inside the image | Go from the image back to the commit |

Even a tag that looks fixed, such as `0.2.0` or a commit, is only a name. Someone can push another image with it. So people read the tag, and machines receive the digest: the deployment gets `name@sha256:...`, and the image that starts is the one that was tested.

## Examples

Add this step at the end of the job `publish`, in `image.yml`. It moves the tag `main` to the new image, asks the registry for the digest and writes it in the summary of the run:

```yaml
      - name: Move the tag main and record the digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
```

`${IMAGE%:*}` is the name without the tag. To go back from an image to its commit, read the labels, with your account in place of `ana`:

```bash
docker pull ghcr.io/ana/stockline-practice:main
docker inspect --format '{{json .Config.Labels}}' ghcr.io/ana/stockline-practice:main
```

If the package is private, `docker pull` asks you to log in first. Then give the value of `revision` to `git show`, in your practice repository.

## Expected results

We ran the job with act and the registry on our own machine. The tag of the commit and the tag `main` received the same digest, because they are two names of one image. These are its labels, in separate lines and with the commit shortened:

```text
"org.opencontainers.image.revision":"b0a4b0f056ec..."
"org.opencontainers.image.source":"https://github.com/Ana/Stockline-Practice"
"org.opencontainers.image.title":"stockline"
"org.opencontainers.image.version":"0.2.0"
```

## Common errors

Writing `latest` in a deployment: two machines that start on different days can run different images. Running again an old run of the workflow: it moves `main` back to an old image. Building the same commit again to "recover" an image: the digest will be another one, because the image records dates. Keep the first.

## Safety

A label is a text that the author of the build wrote. Anyone can build an image that claims your commit. It helps you to investigate your own images, and it proves nothing about an image from someone else. The next lesson adds a proof.

## Guided activity

Use a registry that lives only on your machine. In `stockline-practice`:

```bash
docker run --detach --name registry-test --publish 127.0.0.1:5001:5000 registry:3@sha256:b16f50434f3fc0f545c4b340b166b0d80f229c027859729bff1407396d006586
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=first .
docker push 127.0.0.1:5001/stockline:main
```

The last line of the push shows a digest. Copy it. Then build and push again, with `second`:

```bash
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=second .
docker push 127.0.0.1:5001/stockline:main
```

Before you run `docker pull` and `docker inspect` as in the example, predict:

1. Which `revision` does `127.0.0.1:5001/stockline:main` have?
2. Does `127.0.0.1:5001/stockline@` followed by the first digest still exist? With which `revision`?
3. What does the label `version` say, and why?
4. Production started with `:main` on Monday, and a second machine starts with `:main` today. How would you discover that they are different?

Finish with `docker rm --force --volumes registry-test` and compare with the [answer](../answers/README.md#tags-digests-and-labels).

## Summary

A tag is a name that moves, a digest is the content, and a label is a note inside the image. Publish with a tag, deploy with the digest, and use the label to find the commit.

## Navigation

[Guide](../../../README.md) · [Previous: Publishing to a Registry](../publishing-to-a-registry/README.md) · [Next: Provenance Attestations](../provenance-attestations/README.md)
