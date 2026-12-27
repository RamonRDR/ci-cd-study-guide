# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-27 on Linux:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- Stockline 0.1.0 passes its tests. Its package is identical in two builds, starts, reports its version, records a movement and stops cleanly.
- Every link of the overlap map leads to a file that exists in the published release, in the three languages.

Repository read back on 2026-12-27: public, MIT, `main` at `8e09c19`. The ruleset `main protection` (30489913) is active and requires the four checks in strict mode.

Not verified by this record: Windows and Codex Review. Their evidence belongs to the PR.

## Sprint 2

Sprint 1 closed on 2026-12-27: PR 2 squashed as `21e8c01`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux, with Python 3.13:

- The local commands of M00 were run, and the outputs shown come from them. The log lines of the first workflow come from this repository's run on `main` at `21e8c01`.
- The checker accepts the three answers and rejects the three starts and the 23 planted defects. The workflow reader gives the same result as PyYAML on every workflow of the repository.
- actionlint 1.7.12 and zizmor 1.33.1 report nothing on the correct workflows. actionlint finds two of the three mistakes of the exercise about local checks, as the lesson says.

Not verified: the example workflows were not started on GitHub, the steps on the GitHub pages were read in the documentation and not tried with a new account, and the PowerShell commands of the lessons were run with PowerShell 7 on Linux, not on Windows.
