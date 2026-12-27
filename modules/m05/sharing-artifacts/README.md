# Sharing Artifacts Between Jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build once and use the same file in the next jobs

## Prerequisites

[What to Keep from a Run](../what-to-keep/README.md), with the workflow `package.yml` in your practice repository.

## Concepts

The package exists, but nobody has run it. A second job should do that, and it starts on another machine, without the file. There are two ways to give it one:

- **Build it again:** the job tests a file that it made, and then the machine disappears. The file that people receive is another one, which nobody tested.
- **Bring the same file:** the job downloads the artifact and tests exactly what will be delivered.

The rule is: build once, and use that file in every later job. It needs `needs`, because an artifact exists only after the job that sends it, and the same `name` on both sides.

To know that it is the same file, compare its checksum. A checksum is a number calculated from the content: change one byte, and it is completely different. `tools/package.py` writes it in `dist/SHA256SUMS`, beside the package. The action also compares a checksum of the whole artifact when it downloads, and in version 8 a difference [is an error](https://github.com/actions/download-artifact/blob/v8.0.2/README.md). `SHA256SUMS` is still useful, because it goes with the file when it leaves GitHub.

## Examples

Add this job to `package.yml`, under `jobs`:

```yaml
  smoke:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Run the package
        run: python dist/stockline.pyz --version
```

There is no checkout, and that is on purpose. The user of the package does not have your repository. If the package needs a file that you forgot to pack, this job fails, and a job with the code beside it could pass.

## Expected results

The last two steps of `smoke` show:

```text
stockline.pyz: OK
stockline 0.2.0
```

The two jobs were run with act, each one in its own container. The upload and the download were replaced by copies to a shared folder, for the reason explained in the previous lesson.

## Common errors

Forgetting `path` in the download: the files go to the root of the workspace, and `dist` does not exist. Forgetting `needs`: the two jobs start together, and the artifact is not there yet. Printing the checksum with `sha256sum stockline.pyz` and calling it a verification: nothing was compared, so the step is always green.

## Safety

This checksum finds an accident, not an attack. The list travels in the same artifact, so whoever can change the package can also write a new list. To know who produced a file, you need a signature, which is the subject of the last lesson of this module.

## Guided activity

Part one. In `stockline-practice`, damage the package a little: add one space and a new line at its end. Before you run the last two lines, predict the answer of each one. In Bash:

```bash
python tools/package.py
cd dist
echo " " >> stockline.pyz
sha256sum --check SHA256SUMS
python stockline.pyz --version
```

In PowerShell, compare the two numbers yourself:

```powershell
python tools/package.py
cd dist
Add-Content stockline.pyz " "
(Get-FileHash stockline.pyz).Hash; Get-Content SHA256SUMS
python stockline.pyz --version
```

Part two. The file `practice/m05/sharing-artifacts/start/package.yml` also has two jobs, and both are always green. In the folder of the guide:

```bash
python practice/check.py m05/sharing-artifacts
```

```text
Checking practice/m05/sharing-artifacts/start/package.yml
problem: jobs.smoke.needs: expected package, found (nothing)
problem: jobs.smoke.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.smoke.steps.1.with.name: expected stockline, found (nothing)
problem: jobs.smoke.steps.1.with.path: expected dist, found (nothing)
problem: jobs.smoke.steps.2.run: expected sha256sum --check SHA256SUMS, found python tools/package.py
Result: 5 problem(s).
```

Say what the job `smoke` really tests, and give one situation in which it is green and the kept package is bad. Repair the file and compare with the [answer](../answers/README.md#sharing-artifacts-between-jobs).

## Summary

Build once. Every later job waits for the first one, brings the same file by its name, compares the checksum and only then uses it.

## Navigation

[Guide](../../../README.md) · [Previous: What to Keep from a Run](../what-to-keep/README.md) · [Next: Reproducible Builds](../reproducible-builds/README.md)
