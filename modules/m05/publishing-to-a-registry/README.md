# Publishing to a Registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish an image to the GitHub registry with the token of the job, only from the main branch or a tag

## Prerequisites

[Building the Image](../building-the-image/README.md), with the workflow `image.yml` in your practice repository.

## Concepts

A registry is a server that keeps images. GitHub has one, `ghcr.io`, and a job can publish there with its own token, without any password of yours. Publishing is the first thing in this guide that people outside the repository can receive, so each choice has a reason:

- **Who:** only the job that publishes has `packages: write`. The job that builds runs code of pull requests, so it only reads.
- **When:** only from `main`. A pull request builds and tests, and stops there. A project that publishes by tag uses `startsWith(github.ref, 'refs/tags/v')` in the same place.
- **What:** the image that was tested. It travels as an artifact, as the package did.
- **Name:** `ghcr.io/owner/repository`, only in small letters. The account `Ana` must write `ana`.
- **Link:** the label `org.opencontainers.image.source` has the address of the repository, and GitHub uses it to [connect the two pages](https://docs.github.com/en/packages/learn-github-packages/connecting-a-repository-to-a-package).

## Examples

In `image.yml`, first add the label to the command that builds:

```yaml
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
```

Then add two steps at the end of the job `image`, and the job `publish` after it:

```yaml
      - name: Save the tested image
        run: docker save --output image.tar stockline:test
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
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose the name
        id: name
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
      - name: Publish the tested image
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker load --input image.tar
          docker tag stockline:test "$IMAGE"
          docker push "$IMAGE"
```

`--password-stdin` receives the token by a pipe, so it does not appear in the list of processes. `${GITHUB_REPOSITORY,,}` is Bash for small letters. The tag of the image is the commit.

## Expected results

In the pull request, `publish` is skipped. After you join it to `main`, the job runs. Nothing was published on GitHub for this lesson. We ran the workflow with act and a registry with a login on our own machine, with its address in place of `ghcr.io` and copies in place of the artifact. The job `publish` showed, shortened:

```text
Login Succeeded
Loaded image: stockline:test
The push refers to repository [127.0.0.1:5005/ana/stockline-practice]
```

On GitHub, open the package from your profile, in the tab Packages, and look at its visibility. In December 2026, the documentation has two rules. A package created by a workflow [takes the visibility of the repository](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions), and the first package of a personal account [is private](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility). So do not assume: look. A package that becomes public can never be private again.

## Common errors

"repository name must be lowercase": the name has a capital letter. Pushing the first image by hand from your machine: the package is not connected to the repository, and the token of the job [has no permission](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) to send the next one. Building again in the job `publish`: the image that people download is not the one that you tested.

## Safety

`docker login` writes the token in a file of the runner, and Docker itself warns about it. The token stops working when the job ends, and the machine is discarded. Even so, keep in this job only the steps that publish: no checkout, no tests, and no action except the download. Any code beside them could use the same access.

## Guided activity

The file `practice/m05/publishing-to-a-registry/start/image.yml` publishes in another way. The file is vulnerable on purpose: do not copy it to a repository before you repair it. In the folder of the guide:

```bash
python practice/check.py m05/publishing-to-a-registry
```

```text
Checking practice/m05/publishing-to-a-registry/start/image.yml
problem: job publish, step 2: secret inside the command: secrets.GITHUB_TOKEN
problem: permissions.packages: expected (nothing), found write
problem: jobs.publish.permissions.packages: expected write, found (nothing)
problem: jobs.publish.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.publish.steps.1.run: expected echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin, found docker login ghcr.io --username "$GITHUB_ACTOR" --password "${{ secrets.GITHUB_TOKEN }}"
problem: jobs.publish.steps.2.run: expected echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT", found echo "image=ghcr.io/$GITHUB_REPOSITORY:latest" >> "$GITHUB_OUTPUT"
Result: 6 problem(s).
```

Answer before you repair it:

1. Which job has more access than it needs, and whose code runs there?
2. What does this file do when you open a pull request from a branch of the same repository?
3. The repository is `Ana/stockline-practice`. Which step becomes red? And if the account were `ana`, what would you lose with the tag `latest`?

Repair the file and compare with the [answer](../answers/README.md#publishing-to-a-registry).

## Summary

One job tests and only reads. Another one, only on `main`, receives the tested image, logs in with the token of the job and publishes it with a name in small letters and the commit as its tag.

## Navigation

[Guide](../../../README.md) · [Previous: Building the Image](../building-the-image/README.md) · [Next: Tags, Digests and Labels](../tags-digests-and-labels/README.md)
