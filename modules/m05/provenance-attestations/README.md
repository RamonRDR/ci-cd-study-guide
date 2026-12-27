# Provenance Attestations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Verify where an artifact was built and state what an attestation does not prove

## Prerequisites

[Tags, Digests and Labels](../tags-digests-and-labels/README.md), with the jobs `package` and `smoke` in `package.yml`. To verify, install the [GitHub CLI](https://cli.github.com/) and log in with `gh auth login`.

## Concepts

A checksum says that two files are equal. It does not say who made them. An attestation is a signed sentence that says: "the file with this checksum was produced by this workflow, in this repository, from this commit". The signature uses a temporary identity of the job, the same mechanism that you saw in the last lesson of the previous module, so there is no key to keep or to lose.

Who receives the file verifies the sentence. Nothing improves if nobody verifies. And the sentence is about the origin, not about the quality:

| It proves | It does not prove |
|---|---|
| Which repository and workflow produced the file | That the code is correct or free of malicious lines |
| From which commit and branch | That someone reviewed that commit |
| That the file did not change after the signature | That the tests passed, or that the libraries have no known problem |

In December 2026, new workflows use the action [`actions/attest`](https://github.com/actions/attest). The older `actions/attest-build-provenance` still works, and [since version 4](https://github.com/actions/attest-build-provenance) it only calls the first one. Public repositories have attestations in every current plan.

## Examples

Add this job to `package.yml`, under `jobs`. `id-token: write` lets the job ask for its temporary identity, and `attestations: write` lets it store the result:

```yaml
  attest:
    needs: smoke
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: read
      id-token: write
      attestations: write
    steps:
      - name: Bring the tested package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Sign where it came from
        uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
        with:
          subject-path: dist/stockline.pyz
```

After the change is in `main` and the run is green, verify. The build is reproducible, so you do not even need to download the file: build it on your machine, from the same commit, and ask GitHub about it. Use your account in place of `ana`:

```bash
python tools/package.py
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

## Expected results

We could not try this part: act does not give the temporary identity of GitHub, and signing would publish a record. The job was checked with actionlint and with the documentation of the action, and the options of the command with the source code of `gh`. That code prints "Verification succeeded!" when the file has an attestation that satisfies all the conditions, and ends with an error when it does not. Write down what you see in your run.

## Common errors

Signing before the tests: the signature gives a good appearance to a file that may not work. Signing the file `SHA256SUMS` and verifying the package: the checksum that was signed is the one of the list. Verifying only with `--owner`: a file from any repository of that account is accepted.

## Safety

In a public repository, the attestation also goes to a [public record that nobody can erase](https://docs.github.com/en/actions/concepts/security/artifact-attestations), with the name of the repository and of the workflow. Sign what people will use, not every test build. And do not give these two permissions to a job that runs code of a pull request.

## Guided activity

Part one. Someone runs the verification of the example, with `ana/stockline-practice`. For each file, say if it is accepted, and if accepting it is enough to use it with confidence:

1. The package signed on `main`, with one space added at the end.
2. The same package, without changes, downloaded from another site with the name `stock.pyz`.
3. A package with one more line of code, signed by the same workflow in a fork, `bia/stockline-practice`.
4. A package whose code lets the stock go below zero. The change entered `main` without review.

Part two. In the folder of the guide:

```bash
python practice/check.py m05/provenance-attestations
```

```text
Checking practice/m05/provenance-attestations/start/package.yml
problem: job attest, step 2: action without a full commit SHA: actions/attest@v4
problem: job attest: permission not needed: contents: write
problem: jobs.attest.permissions.attestations: expected write, found (nothing)
problem: jobs.attest.needs: expected smoke, found package
problem: jobs.attest.if: expected github.ref == 'refs/heads/main', found (nothing)
Result: 5 problem(s).
```

Say which problems stop the job and which ones produce a signature that deserves less trust. Repair the file and compare with the [answer](../answers/README.md#provenance-attestations).

## Summary

An attestation connects a file to the workflow and the commit that produced it. Sign the tested file, only on `main`, and verify with the repository, the workflow and the branch. Then judge the code by other means.

## Navigation

[Guide](../../../README.md) · [Previous: Tags, Digests and Labels](../tags-digests-and-labels/README.md)
