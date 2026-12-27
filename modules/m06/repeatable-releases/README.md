# Repeatable Releases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make a release that failed halfway safe to run again

## Prerequisites

[Promoting the Same Artifact](../promoting-the-same-artifact/README.md), with the workflow `release.yml` of [A Release from a Tag](../release-from-a-tag/README.md). The groups of a run are in [Concurrency](../../m02/concurrency/README.md).

## Concepts

A release is a sequence: create the page, send one file, send another, publish. The network can fail between any two. What remains is a half release, and the natural reaction is to press "Re-run jobs". A re-run uses [the same commit and the same tag](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), but it does not erase what the first attempt left.

A safe step does not say "create". It says "make sure that it exists", and looks before it acts:

| What exists for this tag | What the run does |
|---|---|
| Nothing | Creates the draft and sends the files |
| A draft, complete or not | Sends all the files again |
| A published release with the same files | Nothing, and ends green |
| A published release with other files | Changes nothing, and ends red |

The draft is the space where repeating is free. After publication, people may already have the file, so it must not change. GitHub can enforce that: with [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), the files and the tag of a published release are locked, while the title and the notes can still be edited.

## Examples

In `release.yml`, add this at the level of `on` and `jobs`:

```yaml
concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false
```

Two runs of the same tag now wait for each other, and none is cut halfway. Two different tags do not wait. Then replace the job `release`:

```yaml
  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Look at what already exists
        id: state
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Create the draft only if nothing exists
        if: steps.state.outputs.draft == ''
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md
      - name: Put every file in the draft
        if: steps.state.outputs.draft != 'false'
        run: gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber
      - name: A published release must have the same files
        if: steps.state.outputs.draft == 'false'
        run: |
          gh release download "$TAG" --pattern stockline.pyz --pattern SHA256SUMS --dir published
          cmp published/SHA256SUMS dist/SHA256SUMS
          cmp published/stockline.pyz dist/stockline.pyz
```

Why not `gh release view "$TAG"`? It ends with an error when the release does not exist and also when the network fails, and the two cases need different answers. The list gives an empty text only when it could look and found nothing among the 100 newest releases. The value goes to a variable before `echo`, because an error inside `echo "$( )"` would not stop the step.

## Expected results

Both versions of the workflow were run with act and with our small script in the place of `gh`, which copies the behavior that we read in the code of `gh` 2.89.0. We made the script fail when it sent `SHA256SUMS`, and ran everything again. This is what was left:

```text
release.yml of the lesson "A Release from a Tag"
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz
                     draft v0.2.0 with stockline.pyz and SHA256SUMS
release.yml of this lesson
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz and SHA256SUMS
```

With `--draft`, `gh release create` does not look for an earlier draft, so the first version leaves two with the same name. One is incomplete, and a tired person can publish that one.

After the draft was marked as published, a third run ended green without changing it. act does not make two runs wait for each other, so the group comes from the documentation. With another checksum on the page, the third run ended red. It also did with the right list and a package that was changed or missing, which is why the step compares both files. This is the first case:

```text
published/SHA256SUMS dist/SHA256SUMS differ: byte 1, line 1
```

## Common errors

Hiding the error of a file that exists with `|| true`: a real failure becomes green too. Using `--clobber` on a published release: it deletes the file before it sends the new one, so a failure leaves nothing. Waiting too long: a run can be repeated [for 30 days](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) after the first one.

## Safety

To lock what you publish, open Settings, find the section Releases and turn on [Enable release immutability](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes). It is valid only for releases published from then on, so your v0.2.0 is not locked. GitHub also signs a statement with the tag, the commit and the files, and `gh release verify` checks it. These rules were read in December 2026 and not tried here.

## Guided activity

`practice/m06/repeatable-releases/start/release.yml` was "improved" by someone, and it looks at the state without using it. In the folder of the guide:

```bash
python practice/check.py m06/repeatable-releases
```

```text
Checking practice/m06/repeatable-releases/start/release.yml
problem: concurrency.group: expected release-${{ github.ref }}, found release
problem: concurrency.cancel-in-progress: expected false, found true
problem: jobs.release.steps.3.if: expected steps.state.outputs.draft == '', found (nothing)
problem: jobs.release.steps.4.if: expected steps.state.outputs.draft != 'false', found (nothing)
problem: jobs.release.steps.4.run: expected gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber, found gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS
problem: jobs.release.steps.5.if: expected steps.state.outputs.draft == 'false', found (nothing)
Result: 6 problem(s).
```

Predict what remains in each case, with the start file and with the repaired one:

1. The tag v0.2.1 arrives while the release of v0.2.0 is sending its files.
2. The draft has one of the two files, and someone runs the job again.
3. The release was published yesterday, and someone runs the job again by mistake.

Compare with the [answer](../answers/README.md#repeatable-releases).

## Summary

Look at what exists, do only what is missing and never change what was published. Work in a draft, one run at a time per tag, and a failure halfway costs only one more run.

## Navigation

[Guide](../../../README.md) · [Previous: Promoting the Same Artifact](../promoting-the-same-artifact/README.md) · [Next: Correcting a Release](../correcting-a-release/README.md)
