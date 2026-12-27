# Changelog

What changes for people who use Stockline. The newest version is at the top.

## 0.2.0 - 2026-12-27

### Added

- Stockline can keep its data in PostgreSQL: put an address that starts with `postgresql://` in `STOCKLINE_DB` and install `requirements/postgres.txt`.

### What to do

- Nothing, if you use SQLite. The file `stockline.db` of version 0.1.0 still works, and no library is needed.
- Stockline does not copy data from SQLite to PostgreSQL. A new database starts empty.

## 0.1.0 - 2026-12-27

### Added

- An API that records what enters and leaves a stock, and never lets a quantity go below zero.
- The addresses `/movements`, `/stock`, `/health` and `/version`, with the data in a SQLite file.
- `python -m app.server --version`, which shows the version and ends.
