# Promoting the Same Artifact

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Move one artifact through the environments without building it again

## Prerequisites

[A Release from a Tag](../release-from-a-tag/README.md).

## Concepts

A version usually passes through more than one environment: a place to try it, often called staging, and then production. To promote is to take what was approved in one and use it in the next. If each environment builds its own package, staging approves one file and production receives another.

Two builds of the same commit can differ: a library published a new version between them, the base image moved, the tool of the build was updated. And the error appears only in production, the place where nobody tested that file.

So separate what is equal from what changes:

| Equal in every environment | Different in each environment |
|---|---|
| The file, known by its checksum | The port and the address of the database |
| The image, known by its digest | The passwords |

What changes enters from outside, by variables. If you need to open the package to change an address, it is no longer the same package.

## Examples

This workflow builds once and uses the same file in two jobs. They only stand for the environments: each one starts Stockline on its own runner. The next module does a real deployment. On a new branch, create `.github/workflows/promotion.yml`:

```yaml
name: Promotion
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      checksum: ${{ steps.build.outputs.checksum }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        id: build
        run: |
          python tools/package.py
          echo "checksum=$(cut -d ' ' -f 1 dist/SHA256SUMS)" >> "$GITHUB_OUTPUT"
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  staging:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
      STOCKLINE_DB: staging.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo

  production:
    needs: [package, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8092"
      STOCKLINE_DB: production.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo
```

The checksum travels as an output, apart from the file. If someone changed the artifact, its own `SHA256SUMS` could be changed with it. The value that came from the job cannot.

## Expected results

The workflow was run with act, with the upload and the download of the artifact replaced by a copy to a folder. Shortened:

```text
[Promotion/package   ]   ::set-output:: checksum=c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390
[Promotion/staging   ]   | dist/stockline.pyz: OK
[Promotion/staging   ]   | {"version": "0.2.0"}
[Promotion/production]   | dist/stockline.pyz: OK
[Promotion/production]   | {"version": "0.2.0"}
```

Between staging and production, only two variables changed. `curl` may also show a refused connection before the answer: it asked before the server was ready, and tried again.

## Common errors

One branch per environment, with a merge to promote: the merge creates another commit, and another build. A file `config.production` inside the package: the package then knows where it is, and staging never tests that part. Approving a candidate called 0.3.0-rc.1 and then building 0.3.0: the number is inside the file, so the second one is a new file. Test 0.3.0 itself, while its release is a draft.

## Safety

Staging must not have the passwords or the data of production, although the file is the same. That is one more reason to keep the configuration outside: a package with a password inside delivers it to everyone who downloads the package.

## Guided activity

Part one. In `stockline-practice`, build the package, add one byte to it and ask for its version. Predict before: does it still run, and what version does it say?

```bash
python tools/package.py
python -c "open('dist/stockline.pyz', 'ab').write(b'x')"
python dist/stockline.pyz --version
```

Then compare the checksum. In Bash:

```bash
cd dist
sha256sum --check SHA256SUMS
cd ..
```

In PowerShell, compare the two values with your eyes:

```powershell
(Get-FileHash dist/stockline.pyz).Hash.ToLower()
Get-Content dist/SHA256SUMS
```

Part two. `practice/m06/promoting-the-same-artifact/start/promotion.yml` looks like the example. In the folder of the guide:

```bash
python practice/check.py m06/promoting-the-same-artifact
```

```text
Checking practice/m06/promoting-the-same-artifact/start/promotion.yml
problem: jobs.package.outputs.checksum: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: jobs.production.needs: expected ["package", "staging"], found package
problem: jobs.staging.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.production.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.2.run: expected echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check, found python tools/package.py
Result: 6 problem(s).
```

Suppose that staging fails. What happens with production? And which file does production run? Repair the file and compare with the [answer](../answers/README.md#promoting-the-same-artifact).

## Summary

Build once, identify the file by its checksum or the image by its digest, and give each environment only its configuration. Promoting is choosing where that same file runs next.

## Navigation

[Guide](../../../README.md) · [Previous: A Release from a Tag](../release-from-a-tag/README.md) · [Next: Repeatable Releases](../repeatable-releases/README.md)
