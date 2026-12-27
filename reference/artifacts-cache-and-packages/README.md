# Artifacts, Cache and Packages

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

How to keep files, prove that they did not change, and publish and find an image.

## if-no-files-found

Decides what the upload of an artifact does when the path has no file: `warn`, `error` or `ignore`.

**Syntax**

```yaml
if-no-files-found: error
```

**Example**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
```

**Caution:** The default is `warn`: a build that wrote to another folder leaves a green run without any package.

**Learn:** [What to Keep from a Run](../../modules/m05/what-to-keep/README.md) · [Documentation](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#customization-if-no-files-are-found)

## retention-days

Chooses how many days GitHub keeps an artifact. Without it, the setting of the repository decides, normally 90 days.

**Syntax**

```yaml
retention-days: NUMBER
```

**Example**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

**Caution:** In a public repository, 90 days is also the maximum. What users will need next year goes to a release or a registry.

**Learn:** [What to Keep from a Run](../../modules/m05/what-to-keep/README.md) · [Documentation](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#retention-period)

## cache-dependency-path

Tells `actions/setup-python` which file decides the key of the cache. When the file changes, the key changes.

**Syntax**

```yaml
cache: pip
cache-dependency-path: FILE
```

**Example**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/postgres.txt
```

**Caution:** Point it to the list with the exact versions, not to the short `.in` file. The cache has only downloads: the step that installs is still necessary.

**Learn:** [Caching Dependencies](../../modules/m03/caching-dependencies/README.md) · [Documentation](https://github.com/actions/setup-python/blob/v7.1.0/README.md#caching-packages-dependencies)

## sha256sum --check

Compares files with the checksums written in a list, and fails if one is different.

**Syntax**

```bash
sha256sum --check LIST
```

**Example**

```yaml
- name: Check the files that arrived
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Caution:** Without `--check`, the command only prints a number and is always green. The list finds an accident, not an attack: whoever changes the file can also change the list.

**Learn:** [Sharing Artifacts Between Jobs](../../modules/m05/sharing-artifacts/README.md) · [Documentation](https://docs.github.com/en/actions/tutorials/store-and-share-data#validating-artifacts)

## docker login ghcr.io

Opens the registry of GitHub with the token of the job, before an image is published.

**Syntax**

```bash
echo "$TOKEN" | docker login ghcr.io --username USER --password-stdin
```

**Example**

```yaml
- name: Log in to the registry
  env:
    TOKEN: ${{ github.token }}
  run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
```

**Caution:** Do not write the token in `--password`: it would appear in the list of processes. To publish, the job needs `packages: write`.

**Learn:** [Publishing to a Registry](../../modules/m05/publishing-to-a-registry/README.md) · [Documentation](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-in-a-github-actions-workflow)

## docker push

Sends an image to the registry that is written in its name.

**Syntax**

```bash
docker push ghcr.io/OWNER/NAME:TAG
```

**Example**

```yaml
- name: Publish the tested image
  env:
    IMAGE: ${{ steps.name.outputs.image }}
  run: |
    docker tag stockline:test "$IMAGE"
    docker push "$IMAGE"
```

**Caution:** The name accepts only small letters. A push with a tag that already exists moves the tag to the new image, without any warning.

**Learn:** [Publishing to a Registry](../../modules/m05/publishing-to-a-registry/README.md) · [Documentation](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## @sha256:

Names an image by its digest, which is calculated from the content and cannot move.

**Syntax**

```text
IMAGE:TAG@sha256:DIGEST
```

**Example**

```yaml
container: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Caution:** When both are written, the digest decides and the tag only informs. Deploy with the digest: a tag can point to another image tomorrow.

**Learn:** [Tags, Digests and Labels](../../modules/m05/tags-digests-and-labels/README.md) · [Documentation](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pull-by-digest)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Common Actions](../common-actions/README.md) · [Next: Environments and Deployments](../environments-and-deployments/README.md)
