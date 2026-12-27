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

Twelve categories with 100 entries in total. The fields of each entry are defined in Sprint 5.

## Stockline

[Stockline](../../../../stockline/app/server.py) 0.1.0 listens on port 8090 and offers `GET /health`, `GET /version`, `GET /stock` and `POST /movements`. A movement has a `sku` and a nonzero `change`; the quantity of a `sku` is the sum of its movements. Invalid movements return 422, a withdrawal larger than the stock 409, unknown paths 404 and bodies above 4096 bytes 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` and `STOCKLINE_DB` configure the process, and `--version` prints the version and exits. The version has one source: `app/__init__.py`. Later sprints extend this contract by version.

## Learning Hub

The consumer, the lock and the negative cases arrive in Sprint 7.
