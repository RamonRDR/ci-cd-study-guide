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

## Sprint 3

Sprint 2 closed on 2026-12-27: PR 3 squashed as `6d8d395`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The checker accepts the 18 answers and rejects the 18 starts and the 115 planted defects, 92 of them new.
- The example workflows of the lessons ran with act 0.2.99, which imitates GitHub Actions in containers, except where the lesson says otherwise. The outputs shown come from those runs or from the local commands.
- Stockline 0.2.0 passes its 9 tests with SQLite and its 5 tests with PostgreSQL 17. Without the lock, the test of simultaneous withdrawals fails in most runs, but not in all.
- Every package of `stockline/requirements` has an exact version and hashes.

Not verified: nothing of these modules was started on GitHub. act does not imitate concurrency groups, rulesets, the pages of a run or Windows runners, and could not complete the upload of an artifact; those parts come from the documentation read in December 2026. The PowerShell commands were run with PowerShell 7 on Linux.

## Sprint 4

Sprint 3 closed on 2026-12-27: PR 4 squashed as `b48ebf3`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The checker accepts the 32 answers and rejects the 32 starts and the 190 planted defects, 75 of them new.
- The package of Stockline has the same checksum with Python 3.12 and 3.13. The image was built, became healthy, answered from outside and was removed.
- The workflows of the lessons ran with act 0.2.99, except where the lesson says otherwise. The upload and download of artifacts were replaced by copies, the GitHub registry by a local one with a login, `gh` by a small script that imitates its releases, and the identity service by a local server.
- The changelog says that a SQLite file of 0.1.0 works with 0.2.0. That was tried with both versions.

Not verified: nothing of these modules was started on GitHub. Forks, Dependabot, the lockfile extension, the signature and its verification, the publication in `ghcr.io`, a real release, immutable releases, tag rulesets and concurrency groups come from the documentation and the source code read in December 2026. The PowerShell commands were run with PowerShell 7 on Linux.

## Sprint 5

Sprint 4 closed on 2026-12-27: PR 5 squashed as `9190f8a`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The checker accepts the 40 answers and rejects the 40 starts and the 241 planted defects, 51 of them new.
- `scripts/deployment_smoke.py` deployed Stockline with Compose, deployed a version that was healthy and useless, refused it with the check, rolled back and found the data of before.
- The workflows of the lessons ran with act 0.2.99, except where the lesson says otherwise. The registry of GitHub was replaced by a local one, and the transfer of artifacts by copies.
- The 100 entries of the reference have the same code in the three languages. Their YAML examples were accepted by actionlint, inside complete workflows.

Not verified: nothing of these modules was started on GitHub. Environments, approvals, the Deployments page, re-runs, concurrency groups, permissions, billing and schedules come from the documentation read in December 2026. The new form `$/` for local actions and workflows is explained and not used, because actionlint 1.7.12 and act 0.2.99 refuse it. The commands of `gh` in the reference were compared with its manual.

## Sprint 6

Sprint 5 closed on 2026-12-27: PR 6 squashed as `ec677c2`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The checker accepts the 60 answers and rejects the 60 starts and the 386 planted defects. The projects have 75 of them and the challenges 70.
- The answers of 13 quizzes were proved with commands, and CI repeats this on both systems. The others were reviewed by reading, with the documentation or a run in act.
- The outputs shown in the projects come from runs of the starts and the solutions with act 0.2.99. Each solution says what was adapted: copies in place of artifacts, a local registry and a program in place of `gh`.
- The cases of the interviews are fictional. Their logs come from real runs and were shortened; the times of the Mid-level mock are invented, and its text says so.

Not verified: none of these workflows was started on GitHub. Environments, approvals, the order of a matrix, permissions, the registry, `runner.temp` on Windows and Dependabot come from the documentation read in December 2026. Two Python versions and Windows of the matrix project were not seen green. The checker of the image project misses two defects, and its statement says so. Nobody else has followed the projects from start to end, and no external person reviewed the model answers.

## Sprint 7

Sprint 6 closed on 2026-12-27: PR 7 squashed as `ef3e44f`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- Read in Portuguese: the lessons and answers of M00 to M08 and the reference. The longest code examples were cut in this reading, because the checkers and the runs of the earlier sprints cover them. Read in English during Sprint 6 and finished now: the projects, quizzes, challenges, questions and mock interviews. Read as samples: five lessons, a project, a quiz and most of the challenges in Spanish, and five lessons in English.
- A comparison of the 142 pages that exist in three languages found the same code, headings, lists and tables. The 16 differences left are translated placeholders, official pages in another language and one word marked as code. All were reviewed.
- Corrected: four exercises that put text from outside or a token in a command were not called vulnerable in the file, and five pages did not say it beside the exercise. A test now requires both marks. The Portuguese and Spanish pages use one word, "output", for the values of steps and jobs.
- The 69 links to other study guides point to files that exist in the published tag of each guide.
- The reference consumer accepts the frozen files of this version and refuses each invalid case in the tests. It reads the content and never executes it.

Not verified: the external documentation links were read in the earlier sprints and were not opened again. A site does not use the content yet, so nobody saw it there. No person has followed the guide from start to end, and mistakes may remain in the Spanish and English pages that were not read again. The rehearsal on GitHub, with environments, approval and rollback, is planned for Sprint 9.

## Sprint 8

Sprint 7 closed on 2026-12-27: PR 8 squashed as `0a7aa00`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The maintainer chose the symbol A, a continuous loop with an arrow, and the copper `#C26A2D` from a sheet with four symbols and three colors.
- The copper has a contrast of 4.87:1 with the navy background and 3.55:1 with the light one, so it is used in shapes, not in small text. At 24 pixels, the arrow, the book and the code symbol lose detail.
- The 27 shared badges are equal, byte by byte, to the ones in the Learning Hub at the commit recorded in the provenance.
- The README was seen in a simulation of GitHub, on desktop and mobile widths, light and dark. The technical badges were approximations, because their site was not reachable from there.
- The numbers of the technical badges come from the logs of the run on `main` that the README links: 98 repository tests, 60 exercises, 13 proved quizzes and 17 pipeline checks, of which six are of the package, six of the image and five of the deployment.
- The README does not link the Docker guide, because its version 1.0.0 is not published yet.

Not verified by this record: the README on GitHub itself, how each site shows the preview image, which the maintainer uploads in the settings of GitHub, and Windows and Codex Review, which belong to the PR.

## Sprint 9

Sprint 8 closed on 2026-12-27: the maintainer approved the art and the README, and PR 9 was squashed as `7f51d62`, with the four required checks green on `main`.

Checked on 2026-12-27:

- The README now uses the numbers of that run on `main`: 109 repository tests, 60 exercises, 13 proved quizzes and 17 pipeline checks.
- The numbers of the release notes are compared with the curriculum and the assessments, and a test proves that a wrong number is found.
- The description, the website, the MIT license and the 20 topics of the repository match the content and need no change.
- This sprint changes only the presentation, the notes, the records and their checks. The frozen paths are equal to the ones of `7f51d62`.

This record is part of the version, so it was written before the tag. The tag, the release and the preview image are checked after the publication, outside this file.
