# Actions on the Command Line

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands of `gh`, the command line of GitHub, to start, read and publish from your terminal or from a job.

## gh workflow run

Starts a workflow that has `workflow_dispatch`, and gives a value to each input with `-f`.

**Syntax**

```bash
gh workflow run FILE --ref BRANCH -f NAME=VALUE
```

**Example**

```bash
gh workflow run daily.yml -f detail=full
```

**Caution:** Without `--ref`, it uses the file of the default branch, not the one of the branch where you are.

**Learn:** [Manual and Scheduled Runs](../../modules/m01/manual-and-scheduled-runs/README.md) · [Documentation](https://cli.github.com/manual/gh_workflow_run)

## gh run list

Lists the latest runs, with their result and their number, which the other commands ask for.

**Syntax**

```bash
gh run list --workflow FILE --branch BRANCH --limit NUMBER
```

**Example**

```bash
gh run list --workflow tests.yml --branch main --limit 5
```

**Caution:** It shows 20 runs of every branch by default. Filter by branch or by `--commit` before you say that your change passed.

**Learn:** [Reading a Failed Run](../../modules/m08/reading-a-failed-run/README.md) · [Documentation](https://cli.github.com/manual/gh_run_list)

## gh run view

Shows one run and its jobs. With `--log-failed`, it prints only the log of the steps that failed.

**Syntax**

```bash
gh run view RUN_ID --log-failed
```

**Example**

```bash
gh run view 1234567890 --log-failed
```

**Caution:** The number is the one of the run, from `gh run list`, not the one of the pull request. The first error in the log matters more than the last line.

**Learn:** [Reading a Failed Run](../../modules/m08/reading-a-failed-run/README.md) · [Documentation](https://cli.github.com/manual/gh_run_view)

## gh run rerun

Runs again all the jobs of a run or, with `--failed`, only those that failed and the ones that depend on them.

**Syntax**

```bash
gh run rerun RUN_ID --failed
```

**Example**

```bash
gh run rerun 1234567890 --failed --debug
```

**Caution:** It repeats the same commit, so it never tests a fix that you made later. It works for 30 days after the first run.

**Learn:** [Reruns and Flaky Checks](../../modules/m08/reruns-and-flaky-checks/README.md) · [Documentation](https://cli.github.com/manual/gh_run_rerun)

## gh secret set

Saves a secret in the repository, or in an environment with `--env`. It asks for the value without showing it.

**Syntax**

```bash
gh secret set NAME
```

**Example**

```bash
gh secret set WAREHOUSE_KEY
```

**Caution:** Do not write the value in the command with `--body`: it stays in the history of your terminal. GitHub never shows a saved secret again.

**Learn:** [Secrets](../../modules/m04/secrets/README.md) · [Documentation](https://cli.github.com/manual/gh_secret_set)

## gh release create

Creates a release for a tag, with its notes and files.

**Syntax**

```bash
gh release create TAG --verify-tag --draft --notes-file FILE ASSET
```

**Example**

```bash
gh release create v0.2.0 --verify-tag --draft --title "Stockline v0.2.0" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

**Caution:** Without `--verify-tag`, it creates a missing tag by itself, on the last commit of the default branch. Without `--draft`, the page is public at once.

**Learn:** [A Release from a Tag](../../modules/m06/release-from-a-tag/README.md) · [Documentation](https://cli.github.com/manual/gh_release_create)

## gh attestation verify

Checks that a file has a signed statement of the repository that you name.

**Syntax**

```bash
gh attestation verify FILE --repo OWNER/REPOSITORY
```

**Example**

```bash
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

**Caution:** With only `--owner`, a file from any repository of that account is accepted. Also name the workflow and the branch.

**Learn:** [Provenance Attestations](../../modules/m05/provenance-attestations/README.md) · [Documentation](https://cli.github.com/manual/gh_attestation_verify)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Environments and Deployments](../environments-and-deployments/README.md) · [Next: Common Errors](../common-errors/README.md)
