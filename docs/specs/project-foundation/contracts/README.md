# Preliminary contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Version 0.1.0. No integration is active.

## Curriculum manifest

The [manifest](../../../../curriculum/manifest.json) is the planned inventory, checked against its [schema](../../../../schemas/curriculum-manifest.schema.json).

- Entry IDs follow `mNN.semantic-slug` and do not change with titles or translations.
- Order is the navigation order. Prerequisites only point to earlier modules and entries, so cycles are impossible.
- Titles and objectives exist in `en`, `pt-BR` and `es`, with the same number of objectives.
- A planned path must not exist yet. A published entry needs its three files, and a published lesson also needs the fixed section structure.

## Reference

Twelve categories with 100 entries in total. The number of entries of each category is `targetEntries` in the manifest. Each category is one file in [`reference`](../../../../reference/README.md), and each entry has a unique heading and these fields, in this order: what it does, syntax, example, caution, and links to the lesson and to the official documentation. The code is the same in the three languages. [`tests/test_reference.py`](../../../../tests/test_reference.py) proves this contract.

## Stockline

[Stockline](../../../../stockline/app/server.py) 0.2.0 listens on port 8090 and offers `GET /health`, `GET /version`, `GET /stock` and `POST /movements`. A movement has a `sku` and a nonzero `change`; the quantity of a `sku` is the sum of its movements. Invalid movements return 422, a withdrawal larger than the stock 409, unknown paths 404 and bodies above 4096 bytes 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` and `STOCKLINE_DB` configure the process: the last one is a SQLite file or a `postgresql://` address, which needs the packages of `stockline/requirements/postgres.txt`. Also, `--version` prints the version and exits. The version has one source: `app/__init__.py`. `python tools/package.py` writes `dist/stockline.pyz` and `dist/SHA256SUMS`, with the same bytes on every system. The `Dockerfile` builds an image that runs without root, answers a health check and receives `VERSION` and `REVISION` as labels. `python tools/check_release.py v0.2.0` stops when the tag, the code and the top of `CHANGELOG.md` disagree. `compose.yaml` runs the image of `STOCKLINE_IMAGE` on `127.0.0.1`, with the data in a volume. `python tools/check_deployment.py URL VERSION` ends with 1 when the service is not healthy, has another version or cannot record a movement. Later sprints extend this contract by version.

## Practice

Each exercise is a folder `practice/mNN/lesson-slug` with `start`, `answer` and `exercise.json`: the triggers, commands and permissions that the workflow needs, the problems expected in the start and the planted defects, each with the exact problems it must cause. It can also give exact values for paths of the file (`values`), the systems where the commands run (`systems`), values for expressions (`expressions`) and the steps that only GitHub can run, with the reason (`notRun`). [`practice/check.py`](../../../../practice/check.py) reads the learner's file and never runs it. It refuses text from outside (`github.event.*`, `github.head_ref`, `github.ref_name`, `inputs.*`) and secrets written inside `run`, and `pull_request_target` or `workflow_run` with the code of a pull request. It also reads a composite action (`action.yml`) and a job that calls a reusable workflow, which needs a full SHA and secrets by name. [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) proves the checker in CI and runs the commands of each answer on a copy of Stockline. [`scripts/external_checkers.py`](../../../../scripts/external_checkers.py) adds actionlint 1.7.12 and zizmor 1.33.1. [`scripts/postgres_smoke.py`](../../../../scripts/postgres_smoke.py) runs the PostgreSQL tests of Stockline in a disposable container, on Linux. [`scripts/image_smoke.py`](../../../../scripts/image_smoke.py) builds the image and tests a container, on Linux. [`scripts/deployment_smoke.py`](../../../../scripts/deployment_smoke.py) deploys, finds a bad version and rolls back with Compose, on Linux. `also` checks more files of the same exercise, each with its own expectations, and `kind: data` reads a YAML file that is not a workflow, such as `dependabot.yml`. A defect can name another `file`. With `--answer`, the checker reads the published answer.

## Projects and assessments

Each project is a folder of `projects` with its statement, its `solution` and an exercise in `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) checks the sections and that the code in the page is equal to the files.

The files of [`assessments`](../../../../assessments/quizzes.json) are the source of `quizzes`, `challenges` and `interviews`. Nobody edits these pages by hand: `python -m scripts.assessments --write` creates them, CI refuses a page that differs, and `--run` proves the quizzes that have a check. Each record has an ID that does not change and at least one lesson.

## Learning Hub

A site uses one approved commit, with a lock that it keeps itself. The [contract](../../../../integration/contract.json) lists the data files and the frozen paths, the [handoff page](../../../learning-hub/handoff.md) has the rules, and the [reference consumer](../../../../scripts/consumer.py) applies them. CI checks that it refuses each invalid case.
