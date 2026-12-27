# Contributing

[English](CONTRIBUTING.md) · [Português](docs/localized/CONTRIBUTING.pt-BR.md) · [Español](docs/localized/CONTRIBUTING.es.md)

Each PR follows the same gates: approved scope, verified baseline, focused branch, implementation with tests, Actions logs read on the exact HEAD, Codex Review on the exact HEAD, findings fixed and revalidated, a separate final audit, explicit squash authorization and a check of `main` after the merge. No direct push to `main`, auto-merge, bypass, force push or unresolved review thread. A green check is not permission, and checks are never disabled to merge. Commits use Conventional Commits in English and the maintainer's noreply address.

A PR may bring together the modules of one sprint, with at least one commit per module. Contributors may write in parallel, each in a separate folder; one integrator changes the shared files, reviews the whole and answers for the PR.

## Checks

You need Python 3.12 and Git. These use only the standard library:

```bash
python scripts/validate.py
python -m scripts.validate_curriculum
python -m scripts.presentation
python -m scripts.validate_assets
python -m unittest discover -s tests -v
python -m scripts.pipeline_smoke
python -m scripts.practice_contract --run
```

This one downloads actionlint and zizmor, and needs x86-64 Linux or Windows:

```bash
python -m scripts.external_checkers
```

This one needs Linux with Docker. It starts a disposable PostgreSQL, runs the tests of Stockline against it and removes it:

```bash
python -m scripts.postgres_smoke
```

This one also needs Linux with Docker. It builds the Stockline image, tests a container of it and removes both:

```bash
python -m scripts.image_smoke
```

This one also needs Linux with Docker and Compose. It deploys Stockline, deploys a version with a defect, rolls back and removes everything:

```bash
python -m scripts.deployment_smoke
```

The pages of the quizzes, challenges and interviews come from the files of `assessments`. Edit those files, create the pages again, and prove the quizzes that have a check, which needs Bash:

```bash
python -m scripts.assessments --write
python -m scripts.assessments --run
```
