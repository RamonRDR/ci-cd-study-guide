# Service Containers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test Stockline against a disposable PostgreSQL that is ready before the tests start

## Prerequisites

[Caching Dependencies](../caching-dependencies/README.md). Docker is optional: the job runs on GitHub, and only the test on your own machine needs it.

## Concepts

Stockline promises that two simultaneous withdrawals never use the same units. SQLite and PostgreSQL keep that promise with different locks, so a test with SQLite proves nothing about PostgreSQL. The pipeline needs a real server.

`services` starts containers beside the job, before the first step, and removes them at the end. Each run receives an empty database. Four details decide if it works:

- **Image:** with a tag and a digest, so every run uses the same server.
- **Port:** the steps run on the runner, outside the container. `ports` opens the door between the two.
- **Address:** for the same reason, the host is `127.0.0.1`. The name of the service works as an address only when the job itself [runs in a container](https://docs.github.com/en/actions/guides/creating-postgresql-service-containers).
- **Health:** a container that started is not a database that answers. With `--health-cmd`, the job waits for the answer before the first step.

## Examples

Add this job to `tests.yml`, under `jobs`:

```yaml
  postgres:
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
```

Why `-h 127.0.0.1` in the health check? While it creates the database, this image runs a temporary server that listens only on a local socket. Without the option, `pg_isready` can answer "ready" for that one, before the real server.

If you have Docker, start the same database on your machine with `docker run --rm -d --name stockline-db -e POSTGRES_PASSWORD=only-for-this-test -p 127.0.0.1:5432:5432 postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325`. Put the address in the variable, run the same test line, and finish with `docker stop stockline-db`.

## Expected results

The job was run with act and a real PostgreSQL 17 container:

```text
Ran 5 tests in 0.846s

OK
```

One of the five sends 8 withdrawals at the same moment to a stock of 5 units, and expects 3 refusals and 0 units. When we removed the lock from the code, that test failed in 2 of 3 runs. An error of simultaneity does not appear every time, so one green run proves less than it seems.

## Common errors

Replacing the health check by `sleep 10`: it wastes time on a good day and is not enough on a bad one. Skipping the tests when the address is missing: the job would be green without testing anything. Using `services` on `windows-latest`: service containers need a Linux runner.

## Safety

The password is in the file because the database is empty, lives for one minute and cannot be reached from outside. Never point this job to a database that people use, not even a test one that is shared.

## Guided activity

The job in `practice/m03/service-containers/start/tests.yml` fails. In the folder of the guide:

```bash
python practice/check.py m03/service-containers
```

```text
Checking practice/m03/service-containers/start/tests.yml
problem: job postgres: image without a tag and a digest: db: postgres:latest
problem: jobs.postgres.services.db.ports: expected ["5432:5432"], found (nothing)
problem: jobs.postgres.services.db.options: expected --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15, found --name stockline-db
problem: jobs.postgres.steps.3.env.STOCKLINE_TEST_DB: expected postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres, found postgresql://postgres:only-for-this-test@db:5432/postgres
Result: 4 problem(s).
```

These two messages come from the log of a job with only one of the problems. Match each one with its problem, and say which problem can stay hidden behind a green run. Then repair the file:

```text
A: failed to resolve host 'db': [Errno -2] Name or service not known
B: connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

Compare with the [answer](../answers/README.md#service-containers).

## Summary

A service container gives each run an empty and real database. Fix the image, open the port, use `127.0.0.1` from the runner, and wait for an answer instead of a number of seconds.

## Navigation

[Guide](../../../README.md) · [Previous: Caching Dependencies](../caching-dependencies/README.md) · [Next: Coverage and Reports](../coverage-and-reports/README.md)
