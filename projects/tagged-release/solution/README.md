# Tagged Release: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`release.yml`](../../../practice/m09/tagged-release/answer/release.yml)

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false

jobs:
  candidate:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The commit must be in the history of main
        run: git merge-base --is-ancestor HEAD origin/main
      - name: The tag, the code and the changelog must agree
        run: python tools/check_release.py "$TAG" --notes notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - name: The package must answer the version of the tag
        run: test "$(python dist/stockline.pyz --version)" = "stockline ${TAG#v}"
      - name: Write where the package came from
        working-directory: dist
        run: |
          echo "commit $GITHUB_SHA" > BUILD.txt
          echo "run $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID attempt $GITHUB_RUN_ATTEMPT" >> BUILD.txt
          sha256sum BUILD.txt >> SHA256SUMS
      - name: Put the notes beside the files
        run: cp notes.md dist
      - name: Keep the candidate
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: candidate
          path: dist
          if-no-files-found: error

  draft:
    needs: candidate
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - name: Bring the candidate
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: candidate
          path: dist
      - name: Check every file that arrived
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Look for a release of this tag
        id: found
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Never touch a release that is public
        if: steps.found.outputs.draft == 'false'
        run: echo "::error title=Already published::$TAG is public. Correct it with a new version." && exit 1
      - name: Throw away the draft of an earlier attempt
        if: steps.found.outputs.draft == 'true'
        run: gh release delete "$TAG" --yes
      - name: Create the draft with every file
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/BUILD.txt dist/SHA256SUMS
      - name: Bring back what GitHub received
        run: gh release download "$TAG" --dir received
      - name: It must be equal to the candidate
        run: cmp received/SHA256SUMS dist/SHA256SUMS && cd received && sha256sum --check --strict SHA256SUMS
```

## Verification

```bash
python practice/check.py m09/tagged-release --answer
```

```text
Checking practice/m09/tagged-release/answer/release.yml
Result: no problem found.
```

We ran it with act, with a copy to a folder in place of the artifact and a small script of ours in place of `gh`, which keeps "releases" in a folder. So this proves the order and the decisions, not the permission or the page of GitHub. These were the cases:

| Case | Result |
|---|---|
| Nothing exists | Green, a draft with three files |
| The upload fails at `SHA256SUMS` | Red, half a draft |
| The same tag again | Green, the half draft was replaced by a complete one |
| The release is public | Red, and every file of it stayed the same |
| The tag is on a commit outside `main` | Red before anything was built |

The start file, with a public release, deleted it, created another one with the same name, published it at once and was green. That was the call of November. The code of `gh` that we read in December 2026 confirms that `delete` and `download` also find a draft by its tag.

## Decisions

- **Stop, and do not compare.** In [Repeatable Releases](../../../modules/m06/repeatable-releases/README.md), a run over a public release compared the files, because the build gave the same bytes. `BUILD.txt` has the number of the run, so a comparison would always be red and would say nothing. A clear message is better.
- **Make the draft again.** Nobody uses a draft, so deleting it damages nobody, and one run writes all of its files. Sending only the missing file would mix the `BUILD.txt` of two runs. What is lost is any text that a person edited in the draft: the notes belong in `CHANGELOG.md`.
- **The history of `main`.** The tag is a name that anyone with write access can put on any commit. `git merge-base --is-ancestor HEAD origin/main` asks the only question that matters: did this commit pass by the pull requests?
- **Ask the package.** `check_release.py` reads the version in the source. The step after the build asks the file that the customers will run. The first is about the intention, the second is about the result.

## What was left out

An administrator can still delete a public release by hand. A ruleset for tags protects the tag, and [Correcting a Release](../../../modules/m06/correcting-a-release/README.md) creates it. The list of releases reads the 100 newest: for a repository with more, raise the number. The files are not signed.

## Extensions

1. The red run is right. Publish a new version with the fix, and mark the old page so that nobody installs it. The checksum that a customer wrote down must stay true, also for a bad version.
2. Yes, with only the commit and the version, which are the same in every run. You lose the link to the log. It is a fair choice: GitHub deletes old runs one day, and the commit stays.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
