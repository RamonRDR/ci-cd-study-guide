# Caching Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose a cache key that saves time and never decides whether the result is correct

## Prerequisites

[Installing Dependencies](../installing-dependencies/README.md).

## Concepts

Each job downloads the same packages again. A cache keeps the downloaded files between runs. It has a key, which is its name: the job asks for a key, receives the files if they exist, and saves them at the end if they do not.

The rule of this lesson is short: a cache may only save time. If you delete every cache, the result must be the same, only later.

A good key changes when the content must change. `actions/setup-python` builds it from the system, the Python version and a hash of the files in `cache-dependency-path`. Point it to the file that lists the exact versions.

What it keeps is the folder of downloads of pip, not the installed packages. The step that installs is still necessary, and it still checks the hashes.

## Examples

In the job `lint` of `tests.yml`, add two lines to the step of Python:

```yaml
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
```

Without the second line, the action looks for a file called `requirements.txt` or `pyproject.toml`. Stockline has neither, so the step would fail.

## Expected results

A job with the same two lines, for `requirements/postgres.txt`, was run with act twice. These lines come from the first run and then from the second, with the key and the file name shortened:

```text
pip cache is not found
  Downloading psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
Cache saved with the key: setup-python-Linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
```

```text
Cache restored from key: setup-python-linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
  Using cached psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
```

The installation took 1.3 seconds in both. With 4 MB there is almost nothing to save, and restoring a cache also takes time. Measure before you decide that a cache helps.

## Common errors

Using a fixed key, such as `packages`: a saved cache [cannot be changed](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching), so the old files stay there. Waiting for a pull request to use the cache of another one: a run reads only the caches of its own branch, of the base branch and of the default branch. Counting on a cache to exist: GitHub removes one that nobody uses for 7 days.

## Safety

Anyone who can open a pull request can read the content of a cache, so never keep a password in one. And do not trust its content: `--require-hashes` also checks a file that comes from the cache.

## Guided activity

In `practice/m03/caching-dependencies/start/tests.yml`, someone wanted to save more time. In the folder of the guide:

```bash
python practice/check.py m03/caching-dependencies
```

```text
Checking practice/m03/caching-dependencies/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/postgres.txt
problem: jobs.driver.steps.1.with.cache-dependency-path: expected requirements/postgres.txt, found requirements/postgres.in
problem: jobs.driver.steps.2.if: expected (nothing), found steps.python.outputs.cache-hit != 'true'
Result: 3 problem(s).
```

In these paths, positions start at 0, so `steps.2` is the third step. Answer before you repair:

1. The first run is green, and the second one, on the same commit, is red. Which problem causes that, and what does the last step say?
2. Which problem only wastes time, and when?
3. Which one can change what is tested without any warning?

Compare with the [answer](../answers/README.md#caching-dependencies).

## Summary

Cache downloads, never decisions. Take the key from the file with the exact versions, always install, always check the hashes, and measure if the time saved is real.

## Navigation

[Guide](../../../README.md) · [Previous: Installing Dependencies](../installing-dependencies/README.md) · [Next: Service Containers](../service-containers/README.md)
