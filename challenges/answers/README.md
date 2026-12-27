# Challenges: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## 1. The Forgotten Release Branch

[`release-branches.yml`](../../practice/m11/a-forgotten-release-branch/answer/release-branches.yml)

```yaml
name: Release branches
on:
  push:
    branches: [main, "release/**"]
    paths-ignore: ["**.md"]
  pull_request:
    branches: [main, "release/**"]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package
        run: python tools/package.py
      - name: Run the package from its own folder
        working-directory: dist
        run: python stockline.pyz --version
```

In a filter, `*` stops at the slash, so `release*` accepts `release-old` and never `release/0.2`. `**` crosses it. A `paths` list with only exclusions includes nothing, and no push matches: use `paths-ignore`. The pull request had only `main`, and it must have no path filter, because a required check that never starts blocks the merge forever.

The last step is another matter. Each `run` starts in the root of the repository, so the `cd dist` of the previous step is lost, and `working-directory` solves it. That is the only defect with a red log. The others are noticed by an absence: open the Actions tab and look for the run that should exist.

The checker compares the names and does not know your branches. Prove a filter with one push that must start the workflow and one that must not.

## 2. The Numbers That Disappear

[`size.yml`](../../practice/m11/numbers-that-disappear/answer/size.yml)

```yaml
name: Size
on:
  pull_request:

permissions:
  contents: read

jobs:
  size:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      LIMIT: "150"
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Count the lines
        id: count
        run: |
          total="$(cat app/*.py | wc -l)"
          if [ "$total" -gt "$LIMIT" ]; then big=true; else big=false; fi
          echo "total=$total" >> "$GITHUB_OUTPUT"
          echo "big=$big" >> "$GITHUB_OUTPUT"
      - name: Show the size
        env:
          TOTAL: ${{ steps.count.outputs.total }}
        run: echo "Stockline has $TOTAL lines, and the limit is $LIMIT" >> "$GITHUB_STEP_SUMMARY"
      - name: Warn the reviewer
        if: steps.count.outputs.big == 'true'
        run: echo "::warning title=Size::Stockline passed the limit of $LIMIT lines"
```

Four small errors, and all of them end with an empty text and a green step. `LIMIT` belonged to the step of the summary, so the comparison received nothing. Bash wrote `integer expression expected` in the log, and inside an `if` that is only "no". The second output used one `>` and erased `total`. The summary read `$total`, a variable of a shell that had already ended. And an output is always text: `'true'` is not equal to the boolean `true`, so the warning could never run.

You notice it by reading the summary as a person would: two spaces in the middle of a sentence mean an empty value. Then follow the value back to the step that made it.

The checker does not know if 150 is a good limit, or if lines are a good measure. With act, the repaired file showed 165 and the warning.

## 3. Jobs Out of Order

[`candidate.yml`](../../practice/m11/jobs-out-of-order/answer/candidate.yml)

```yaml
name: Candidate
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      number: ${{ steps.read.outputs.number }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: read
        run: echo "number=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"

  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests

  package:
    needs: [version, test]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: The package must say the version of the code
        env:
          NUMBER: ${{ needs.version.outputs.number }}
        run: python dist/stockline.pyz --version | grep -x -F "stockline $NUMBER"

  warn:
    needs: [version, test, package]
    if: ${{ failure() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Say what happened to each job
        env:
          VERSION: ${{ needs.version.result }}
          TEST: ${{ needs.test.result }}
          PACKAGE: ${{ needs.package.result }}
        run: echo "No candidate today. version $VERSION, test $TEST, package $PACKAGE" >> "$GITHUB_STEP_SUMMARY"
```

`package` waited only for `version`, so a failed test did not stop it. `warn` knew only `package`, and its condition had no status function. Without one, GitHub also asks that every needed job succeeded, so "run when it failed" could never be true. `failure()` replaces that rule, and the three names in `needs` let the job read each result.

The version had two errors that protected each other. The output read a step called `version`, whose `id` is `read`, so the number was empty. And `grep -F "stockline "` accepts any version. With `-x`, the whole line must be equal, and an empty number becomes red. actionlint finds the first error, not the second.

To see it, plant a failing test on a branch. The checker reads only the text: it does not know if somebody opens the summary, so a real team also needs a warning that arrives.

## 4. Coverage in the Wrong Order

[`coverage.yml`](../../practice/m11/coverage-in-the-wrong-order/answer/coverage.yml)

```yaml
name: Coverage
on:
  pull_request:

permissions:
  contents: read

jobs:
  coverage:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Measure while the tests run
        run: python -W error -m coverage run --source app -m unittest discover -s tests
      - name: Show the table
        run: python -m coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
      - name: Require the minimum
        run: python -m coverage report --fail-under=80
```

The order was the main problem. `setup-python` came after the installation, so the package went to the Python of the image and the next steps used another one. That gives a green installation and `No module named coverage`. And the minimum came before the table: when it fails, the next step does not run, and the table disappears exactly when someone needs it.

`--source tests` measured the tests themselves. Almost every line of a test runs, so the number is high and says nothing about the program. `dev.in` has versions without hashes; the pipeline installs from `dev.txt`.

You notice the wrong source by reading the names in the table, not the total. With act, the repaired file gave 86%. The checker cannot say if 80 is a good minimum, or if the tests that run those lines look at the results.

## 5. One Name for Three Artifacts

[`versions.yml`](../../practice/m11/one-name-for-three-artifacts/answer/versions.yml)

```yaml
name: Versions
on:
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    strategy:
      fail-fast: false
      matrix:
        python: ["3.12", "3.13", "3.14"]
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ matrix.python }}
      - name: Run the tests and keep the text
        shell: bash
        env:
          PYTHON: ${{ matrix.python }}
        run: |
          mkdir results
          python -W error -m unittest discover -s tests 2>&1 | tee "results/python-$PYTHON.txt"
      - name: Send the text of this version
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: result-${{ matrix.python }}
          path: results
          if-no-files-found: error
          retention-days: 3

  table:
    needs: test
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Bring the texts of all versions
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          pattern: result-*
          path: results
          merge-multiple: true
      - name: Show the last line of each one
        run: |
          for file in results/*.txt; do
            echo "- $(basename "$file" .txt): $(tail -n 1 "$file")" >> "$GITHUB_STEP_SUMMARY"
          done
```

A matrix multiplies the step that uploads, and an artifact name must be unique in a run, so the second job that sends `result` fails. Putting the version in the name solves that and creates the next problem: with `merge-multiple`, three files called `python.txt` land in one folder and only one survives. The file needs the version too.

The other half is about bad days. `fail-fast` cancels the versions that you wanted to compare, and the default `success()` skips both the upload and the table. `${{ !cancelled() }}` keeps the evidence and does not change the color: `pipefail`, from `shell: bash`, still makes the step red.

In review, ask of every matrix: what does each job write, and with which name? The checker does not see the files arrive. The steps were run here one by one, but not the upload, which act cannot complete. The conflict is described in the README of the action.

## 6. The Cache That Is Never Ready

[`wheels.yml`](../../practice/m11/a-cache-that-is-never-ready/answer/wheels.yml)

```yaml
name: Wheels
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  driver:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Look for the packages of this list
        id: wheels
        uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
        with:
          path: wheels
          key: wheels-${{ runner.os }}-3.12-${{ hashFiles('requirements/postgres.txt') }}
      - name: Download them if this exact list was not kept
        if: steps.wheels.outputs.cache-hit != 'true'
        run: python -m pip download --require-hashes -r requirements/postgres.txt --dest wheels
      - name: Install without the network
        run: python -m pip install --no-index --find-links wheels --require-hashes -r requirements/postgres.txt
      - name: Load the driver
        run: python -c "import psycopg; print(psycopg.__version__)"
```

`cache-hit` has three values, not two: `true` for the exact key, `false` when `restore-keys` found a similar one, and an empty text when nothing was found. With `== 'false'`, the first run skips the download and there is nothing to install. `!= 'true'` covers both cases.

The key with `github.sha` is new at each commit, so it saves a copy that no other commit can use. The key must change when the content must change, and here that is the list. The `path` pointed to the folder of pip, which this job does not fill. And without `--require-hashes`, the installation trusted anything that came from the cache.

Read the line `Cache not found for input keys` in the log and compare the key of two runs. With act, the second run of the repaired file found the cache and skipped the download. The checker does not measure whether this cache saves any time for a list so small.

## 7. Updates Nobody Reads

[`dependabot.yml`](../../practice/m11/updates-nobody-reads/answer/dependabot.yml)

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: pip
    directory: /requirements
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
    open-pull-requests-limit: 2
    groups:
      tools:
        patterns: [ruff, coverage]
  - package-ecosystem: docker
    directory: /
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
```

Two of these errors make noise, and the others make silence. `daily` without a group fills the list of pull requests, and a list that nobody reads protects nobody. The silence is worse: `directory` had a path of another repository, `open-pull-requests-limit: 0` turns the version updates off, and the image had no entry. No workflow becomes red because of any of them.

The group with `"*"` would join the driver to the tools. A new linter and a new driver carry different risks, so they deserve separate decisions. Without `cooldown`, the packages would wait only the default, 3 days in December 2026.

To notice silence, ask when the last pull request of each kind arrived. The Dependabot log, in the dependency graph of the repository, says what it looked at. The checker compares values and does not know your folders. This file was compared with the documentation, because Dependabot runs only on GitHub.

## 8. An Action and Its Caller

[`action.yml`](../../practice/m11/an-action-and-its-caller/answer/action.yml)

```yaml
name: Python and packages
description: Install Python and the exact packages of one list
inputs:
  list:
    description: File of the folder requirements, without .txt
    required: true
runs:
  using: composite
  steps:
    - name: Refuse a list that does not exist
      shell: bash
      env:
        LIST: ${{ inputs.list }}
      run: |
        if [ ! -f "requirements/$LIST.txt" ]; then
          echo "::error::There is no list '$LIST' in the folder requirements"
          exit 1
        fi
    - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
      with:
        python-version: "3.12"
        cache: pip
        cache-dependency-path: requirements/${{ inputs.list }}.txt
    - name: Install the exact packages
      shell: bash
      env:
        LIST: ${{ inputs.list }}
      run: python -m pip install --require-hashes -r "requirements/$LIST.txt"
```

[`quality.yml`](../../practice/m11/an-action-and-its-caller/answer/quality.yml)

```yaml
name: Quality
on:
  pull_request:

permissions:
  contents: read

jobs:
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: ./.github/actions/packages # zizmor: ignore[self-repository]
        with:
          list: dev
      - name: Look for errors
        run: ruff check

  driver:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: ./.github/actions/packages # zizmor: ignore[self-repository]
        with:
          list: postgres
      - name: Load the driver
        run: python -c "import psycopg; print(psycopg.__version__)"
```

The two files had errors that looked like one. In the caller, `lint` used the action before the checkout, so the folder `.github` did not exist yet, and `driver` sent `packages`, an input that nobody declared. GitHub gives only a warning for an unknown input. In the action, `INPUT_LIST` exists for actions written in JavaScript or Docker; a composite one receives nothing by itself, so the value goes by `env`. `required: true` stops nothing either, and `::error` only writes, so `exit 1` is necessary.

The last `run` had no `shell`, and the cache used `dev.txt` for every list, so a change in `postgres.txt` would never give a new key.

Test an action like a function: with a good value, a wrong one and none. The checker reads each file against its expectations and does not call one from the other. With act, both jobs of the repaired files passed.

## 9. Both Sides of a Call

[`database-check.yml`](../../practice/m11/both-sides-of-a-call/answer/database-check.yml)

```yaml
name: Database check
on:
  workflow_call:
    inputs:
      python-version:
        description: Python that runs the tests
        type: string
        required: true
    outputs:
      server:
        description: Version of the server that answered
        value: ${{ jobs.database.outputs.server }}

permissions:
  contents: read

jobs:
  database:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      server: ${{ steps.server.outputs.server }}
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    env:
      STOCKLINE_TEST_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ inputs.python-version }}
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Run the PostgreSQL tests
        run: python -W error -m unittest discover -s tests_postgres
      - name: Ask the server for its version
        id: server
        run: echo "server=$(python -c 'import os, psycopg; print(psycopg.connect(os.environ["STOCKLINE_TEST_DB"]).info.server_version)')" >> "$GITHUB_OUTPUT"
```

[`candidate.yml`](../../practice/m11/both-sides-of-a-call/answer/candidate.yml)

```yaml
name: Candidate database
on:
  push:
    branches: ["release/**"]

permissions:
  contents: read

jobs:
  database:
    strategy:
      fail-fast: false
      matrix:
        python: ["3.12", "3.14"]
    uses: ./.github/workflows/database-check.yml # zizmor: ignore[self-repository]
    with:
      python-version: ${{ matrix.python }}

  report:
    needs: database
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Record the server
        env:
          SERVER: ${{ needs.database.outputs.server }}
        run: echo "The tests passed on PostgreSQL $SERVER" >> "$GITHUB_STEP_SUMMARY"
```

The called file had an input without `type`, asked for `contents: write` although the caller gives only `read`, and tried to publish a value of `steps`. An output goes up one level at a time: step, job, call, and then `needs.database.outputs`. If one level is missing, the report prints an empty text.

On the other side, `env` is not accepted beside `uses`, and it would not arrive anyway. The answer to a refused permission is to lower the called file, not to raise the caller: it only reads.

The missing health check is the one that a green run hides, because the installation usually gives the server time to start. With a matrix, all calls write to the same output and the last one wins; here both use the same server. With act, one version at a time, the tests passed and the summary showed the server. The checker does not prove that GitHub accepts the pair.

## 10. A Tag for the Newest Correction

[`short-tag.yml`](../../practice/m11/a-tag-for-the-newest-correction/answer/short-tag.yml)

```yaml
name: Short tag
on:
  release:
    types: [published]

permissions:
  contents: read

concurrency:
  group: stockline-short-tag
  cancel-in-progress: false

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      image: ${{ steps.names.outputs.image }}
      short: ${{ steps.names.outputs.short }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.event.release.tag_name }}
        run: python3 tools/check_release.py "$TAG"
      - name: Prepare the two names
        id: names
        env:
          TAG: ${{ github.event.release.tag_name }}
        run: |
          number="${TAG#v}"
          echo "image=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_OUTPUT"
          echo "short=${number%.*}" >> "$GITHUB_OUTPUT"

  tag:
    needs: version
    if: ${{ !github.event.release.prerelease }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      packages: write
    env:
      IMAGE: ${{ needs.version.outputs.image }}
      SHORT: ${{ needs.version.outputs.short }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Give the short tag to the image of this commit
        run: docker buildx imagetools create --prefer-index=false --tag "$IMAGE:$SHORT" "$IMAGE:$GITHUB_SHA"
      - name: Both names must have one digest
        run: |
          commit="$(docker buildx imagetools inspect "$IMAGE:$GITHUB_SHA" --format '{{.Manifest.Digest}}')"
          short="$(docker buildx imagetools inspect "$IMAGE:$SHORT" --format '{{.Manifest.Digest}}')"
          echo "$SHORT is $short" >> "$GITHUB_STEP_SUMMARY"
          test "$commit" = "$short"
```

GitHub does not send `created` for a draft, and the pipeline of this project creates drafts, so the event must be `published`. The condition had the opposite error of the one with outputs: here `prerelease` is a real boolean, and compared with the text `'false'` it is never equal. The name of a tag is text from outside, so it goes by `env`.

The serious one is the build. A second build of the same commit can be another image. `docker buildx imagetools create` gives a new name to what already exists. For an image of one platform, it creates a list around it, with another digest, unless you add `--prefer-index=false`. The last step compares the two digests. In a local registry, they were equal only with this option.

The checker does not see the order of releases: if v0.2.1 is published after v0.2.2, the tag goes back. It also does not see who published. If a workflow publishes with `GITHUB_TOKEN`, this event starts nothing.

## 11. One Site at a Time

[`sites.yml`](../../practice/m11/one-site-at-a-time/answer/sites.yml)

```yaml
name: Sites
on:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      packages: read
    outputs:
      image: ${{ steps.digest.outputs.image }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Read the digest once for every site
        id: digest
        run: |
          name="ghcr.io/${GITHUB_REPOSITORY,,}"
          digest="$(docker buildx imagetools inspect "$name:$GITHUB_SHA" --format '{{.Manifest.Digest}}')"
          echo "image=$name@$digest" >> "$GITHUB_OUTPUT"

  deploy:
    needs: image
    runs-on: ubuntu-latest
    timeout-minutes: 10
    strategy:
      fail-fast: true
      max-parallel: 1
      matrix:
        site: [north, south]
    permissions:
      contents: read
      packages: read
    environment: ${{ matrix.site }}
    concurrency:
      group: stockline-${{ matrix.site }}
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.image.outputs.image }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the image to run
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: |
          version="$(python3 -c 'import app; print(app.__version__)')"
          python3 tools/check_deployment.py http://127.0.0.1:8090 "$version"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

Each accident has its line. A matrix runs its jobs together, so both sites received the bad image; `max-parallel: 1` with `fail-fast` makes north the trial of south. One shared group with `cancel-in-progress: true` let the second job of the same matrix cancel the first. And each site asked for `:main` by itself, at a different moment; the digest is now read once and travels as an output.

`environment: production` for both would give one approval rule, one set of secrets and one history for two places. The missing check is why nobody stopped after north: a container that starts can still be useless.

The start file is green on a calm day, so look for it in review, with the question "what happens if this stops halfway?". The deployment steps were run here with a local registry and Compose. The order of the sites and the approvals come from the documentation, and the checker proves neither.

## 12. A Comment for a Fork

[`measure.yml`](../../practice/m11/a-comment-for-a-fork/answer/measure.yml)

```yaml
name: Measure
on:
  pull_request:

permissions:
  contents: read

jobs:
  measure:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Write the number of the pull request and the size
        env:
          NUMBER: ${{ github.event.pull_request.number }}
        run: |
          mkdir facts
          echo "$NUMBER:$(cat app/*.py | wc -l)" > facts/size
      - name: Send the file to the other workflow
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: facts
          path: facts
          if-no-files-found: error
          retention-days: 1
```

[`comment.yml`](../../practice/m11/a-comment-for-a-fork/answer/comment.yml)

```yaml
name: Comment
on:
  workflow_run: # zizmor: ignore[dangerous-triggers] runs no code of the pull request, only reads two numbers
    workflows: [Measure]
    types: [completed]

permissions: {}

jobs:
  comment:
    if: github.event.workflow_run.conclusion == 'success'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      actions: read
      pull-requests: write
    steps:
      - name: Bring the file
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: facts
          path: facts
          run-id: ${{ github.event.workflow_run.id }}
          github-token: ${{ github.token }}
      - name: Accept only numbers
        run: |
          [[ "$(cat facts/size)" =~ ^[0-9]{1,9}:[0-9]{1,9}$ ]]
      - name: Comment in the pull request
        env:
          GH_TOKEN: ${{ github.token }}
        run: |
          IFS=: read -r number total < facts/size
          gh pr comment "$number" --repo "$GITHUB_REPOSITORY" --body "With this change, Stockline has $total lines."
```

`workflow_run` has a token that writes, and the file downloaded the code of the pull request beside that token, with `contents: write`. This job needs data, not code.

It never started because `workflows` asks for the `name`, not for the file. Without `run-id` and the token, the download looks only in its own run. The first file sent everything, and its write permission never reaches a fork, so it only added risk for branches of the repository.

The artifact was written by a job that ran a stranger's code, so treat it as a letter from a stranger. The two anchors, `^` and `$`, matter: without them, any text that contains the numbers passes. The author can still lie, and choose another number of pull request. Then your comment appears in the wrong place. To notice this kind of file, look for a checkout beside `workflow_run`. The checker sees no lie, and this pair never ran on GitHub.

---

[Guide](../../README.md) · [Back to the statements](../../challenges/README.md)
