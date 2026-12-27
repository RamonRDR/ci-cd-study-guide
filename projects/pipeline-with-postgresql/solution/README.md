# Pipeline with PostgreSQL: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`database.yml`](../../../practice/m09/pipeline-with-postgresql/answer/database.yml)

```yaml
name: Database
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Run the PostgreSQL tests
        env:
          STOCKLINE_TEST_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: python -W error -m unittest discover -s tests_postgres

  old-data:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - name: Bring the code that is already accepted
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          ref: ${{ github.base_ref || github.event.before }}
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: The old code records three movements
        env:
          STOCKLINE_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: python -c "import os; from app.stock import Stock; s = Stock(os.environ['STOCKLINE_DB']); s.move('BOLT-M8', 40); s.move('BOLT-M8', -15); s.move('NUT-M8', 7)"
      - name: Take the data out of the database
        env:
          DATABASE: ${{ job.services.db.id }}
        run: docker exec "$DATABASE" pg_dump --username postgres --no-owner postgres > old-stock.sql
      - name: Keep the data for the next job
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: old-stock
          path: old-stock.sql
          if-no-files-found: error
          retention-days: 1

  upgrade:
    needs: old-data
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Bring the old data
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: old-stock
      - name: Put the old data in this database
        env:
          DATABASE: ${{ job.services.db.id }}
        run: docker exec --interactive "$DATABASE" psql --username postgres --quiet --set ON_ERROR_STOP=1 postgres < old-stock.sql
      - name: The new code reads it and records one more
        env:
          STOCKLINE_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: |
          python -c "import os; from app.stock import Stock; s = Stock(os.environ['STOCKLINE_DB']); assert s.quantities() == {'BOLT-M8': 25, 'NUT-M8': 7}, s.quantities(); assert s.move('BOLT-M8', -5) == 20"

  database:
    needs: [tests, old-data, upgrade]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Skipped is not good enough
        env:
          RESULTS: ${{ join(needs.*.result, ' ') }}
        run: test "$RESULTS" = "success success success"
```

## Verification

```bash
python practice/check.py m09/pipeline-with-postgresql --answer
```

```text
Checking practice/m09/pipeline-with-postgresql/answer/database.yml
Result: no problem found.
```

We ran both files with act and a proposal that renames the column. With the start file, all four jobs were green. With the answer, the 5 PostgreSQL tests still passed, and these are the lines that matter, shortened:

```text
[Database/tests] 🏁  Job succeeded
[Database/old-data] 🏁  Job succeeded
[Database/upgrade ]   | psycopg.errors.UndefinedColumn: column "units" does not exist
[Database/upgrade ]   ❌  Failure - Main The new code reads it and records one more
[Database/database]   ❌  Failure - Main Skipped is not good enough
```

act needed four adaptations: the artifact was a copy to a folder, the old code came from a local repository, the jobs with a database ran one after the other because they share a machine, and the container was found by its port, because act 0.2.99 leaves `job.services.db.id` empty. On GitHub, [the documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context) promises that value. In a separate test, `psql` with a wrong table ended with code 0, and with `ON_ERROR_STOP=1` it ended with code 3.

## Decisions

- **Whose code writes.** Without `ref`, checkout brings the proposal in the two jobs, so the new code reads what the new code wrote. `github.base_ref` exists only in a pull request, and `github.event.before` is the previous commit in a push.
- **Two jobs and a file.** Each job has its own service, so the data does not travel by itself. One job with two checkouts also works and is faster, but the second code could use by accident a file or a package of the first. We chose the clean separation; a small team may choose the other.
- **Compare with success.** The start file looks for the word `failure`. When `old-data` fails, `upgrade` is skipped, and `database` did not even list `old-data` in `needs`. It received "success skipped" and would have been green.
- **`tests` waits for nobody.** Two independent answers arrive sooner, and one failure does not hide the other.

## What was left out

Three movements do not show if a change is slow on a large table, and a lock of some minutes in production would pass here. The password is written in the file because the database is disposable and lives only in the job. A real one never goes in a workflow.

## Extensions

1. At least three. First add `units`, empty, and write both columns while reading `change`. Then fill the old rows and read `units`. Last, after you are sure that you will not go back, remove `change`. Each one reads the data that the previous one wrote. [Database Changes](../../../modules/m07/database-changes/README.md) plays the four versions.
2. No. The file would be an artifact that other people can download, and code of a pull request would read it. Look instead at the shape of the real data, and add invented cases that have it: a negative movement, a very long `sku`, thousands of rows.
3. If the old code can read what the new code writes. The same two jobs, with the two codes exchanged, would answer it. Add that when a rollback is part of your plan.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
