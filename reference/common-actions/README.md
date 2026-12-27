# Common Actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

The actions that this guide uses, each one with its commit, its main inputs and its limit.

## actions/checkout

Brings the code of the repository to the machine of the job.

**Syntax**

```yaml
- uses: actions/checkout@SHA
  with:
    persist-credentials: false
    fetch-depth: NUMBER
```

**Example**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Caution:** By default it leaves the token configured for Git; `persist-credentials: false` avoids that. It also brings only one commit, and `fetch-depth: 0` brings the whole history.

**Learn:** [Using Actions](../../modules/m01/using-actions/README.md) · [Documentation](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## actions/setup-python

Installs a version of Python and can keep the downloads of pip in a cache.

**Syntax**

```yaml
- uses: actions/setup-python@SHA
  with:
    python-version: "VERSION"
```

**Example**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/dev.txt
```

**Caution:** Write `python-version` with a hyphen and the version in quotes. With an underscore, the action only warns and uses the Python of the image.

**Learn:** [Using Actions](../../modules/m01/using-actions/README.md) · [Documentation](https://github.com/actions/setup-python/blob/v7.1.0/README.md#basic-usage)

## actions/cache

Keeps files between runs under a key, to save time. It is for tools whose setup action has no cache of its own.

**Syntax**

```yaml
- uses: actions/cache@SHA
  with:
    path: FOLDER
    key: NAME-${{ hashFiles('FILE') }}
```

**Example**

```yaml
- uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
  with:
    path: .ruff_cache
    key: ruff-${{ runner.os }}-${{ hashFiles('requirements/dev.txt', 'app/**') }}
```

**Caution:** A saved cache never changes, so a fixed key keeps old files. If you delete every cache, the result must be the same, only later.

**Learn:** [Caching Dependencies](../../modules/m03/caching-dependencies/README.md) · [Documentation](https://github.com/actions/cache/blob/v6.1.0/README.md#usage)

## actions/upload-artifact

Sends files of the job to GitHub, for the next jobs or for people.

**Syntax**

```yaml
- uses: actions/upload-artifact@SHA
  with:
    name: NAME
    path: PATH
```

**Example**

```yaml
- name: Keep the package
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
    retention-days: 7
```

**Caution:** Anyone signed in to GitHub can download the artifacts of a public repository. Send one folder, never the whole project.

**Learn:** [What to Keep from a Run](../../modules/m05/what-to-keep/README.md) · [Documentation](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#usage)

## actions/download-artifact

Brings an artifact of the same run to this job, so that it uses the file that was already built.

**Syntax**

```yaml
- uses: actions/download-artifact@SHA
  with:
    name: NAME
    path: FOLDER
```

**Example**

```yaml
- name: Bring the package
  uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
  with:
    name: stockline
    path: dist
```

**Caution:** The job needs `needs`, or the artifact may not exist yet. Without `path`, the files go to the root of the workspace.

**Learn:** [Sharing Artifacts Between Jobs](../../modules/m05/sharing-artifacts/README.md) · [Documentation](https://github.com/actions/download-artifact/blob/v8.0.2/README.md#usage)

## actions/attest

Signs a statement that says which workflow, repository and commit produced a file.

**Syntax**

```yaml
- uses: actions/attest@SHA
  with:
    subject-path: FILE
```

**Example**

```yaml
- name: Sign where it came from
  uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
  with:
    subject-path: dist/stockline.pyz
```

**Caution:** The job needs `id-token: write` and `attestations: write`. The signature proves the origin, not that the program is correct.

**Learn:** [Provenance Attestations](../../modules/m05/provenance-attestations/README.md) · [Documentation](https://github.com/actions/attest/blob/v4.2.2/README.md#usage)

## ./.github/actions/NAME

Runs an action that lives in your own repository, to avoid repeating the same steps in several jobs.

**Syntax**

```yaml
- uses: ./.github/actions/NAME
  with:
    INPUT: VALUE
```

**Example**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - uses: ./.github/actions/python-packages
    with:
      requirements: requirements/dev.txt
```

**Caution:** The path is read on the machine of the job, so the checkout must come first. In its `action.yml`, each `run` needs a `shell`. In December 2026, GitHub also has the form `$/`, which needs no checkout; this guide uses `./`.

**Learn:** [Composite Actions](../../modules/m08/composite-actions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-an-action-in-the-same-repository-as-the-workflow)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Permissions](../permissions/README.md) · [Next: Artifacts, Cache and Packages](../artifacts-cache-and-packages/README.md)
