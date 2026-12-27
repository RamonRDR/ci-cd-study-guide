# Pipeline Security Review: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`delivery.yml`](../../../practice/m09/pipeline-security-review/answer/delivery.yml)

```yaml
name: Delivery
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
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact tools
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Run the tests
        run: python -W error -m unittest discover -s tests

  package:
    needs: tests
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package once
        run: python tools/package.py
      - name: Keep only the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: package
          path: dist
          if-no-files-found: error
          retention-days: 7

  send:
    needs: package
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions: {}
    environment: warehouse
    concurrency:
      group: warehouse
      cancel-in-progress: false
    steps:
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: package
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Send it to the warehouse
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## Verification

```bash
python practice/check.py m09/pipeline-security-review --answer
```

```text
Checking practice/m09/pipeline-security-review/answer/delivery.yml
Result: no problem found.
```

On the start file, actionlint gave one finding, the text of the comment inside the command. zizmor 1.33.1 showed five: that same text, the event, the permissions, the action without a commit and the credentials that checkout keeps. Neither of them spoke of the key in every step, the key in the address, the delivery without tests, the artifact with everything or the tool without a version.

With act, the new file ran as a pull request: `tests` was green and the other two did not run. We did not run `send`, because the warehouse is invented. We tried only its command, with a small server on our machine, and the server received the package and the invented key in the header.

## Decisions

This is a model of the review. Yours can have another order, if you defend it.

| Order | Finding | Reach | Who, and how likely | Repair |
|---|---|---|---|---|
| 1 | The text of a comment enters a command | The key and a token that can write everything | Anyone who can comment; very likely in a public repository | Remove the job and the event, today |
| 2 | The key was in addresses, and in every step | The packages of the shop in the warehouse | Whoever reads the logs of the servers in the path; possible for a year | A new key, today; then only in one step |
| 3 | An action from `main` receives the key | The key, and the token of the job | The owners of that repository, or who enters their account; unlikely, very serious | Remove it: the delivery does not need it |
| 4 | `write-all` for every job | Makes all the others worse | Nobody alone; it multiplies | One line |
| 5 | `send` waits for no test and no person | A broken package arrives at the customers | The team, by accident; certain one day | `needs` and an environment |
| 6 | `ruff` without a version, and checkout keeps the token | Code of others runs beside the key | Whoever publishes a bad version; unlikely | The file with hashes, and one option |
| 7 | The artifact has every file, hidden ones too | Any file that a step leaves there one day | Whoever can read the repository; small today | Only `dist` |
| 8 | `curl` without `-f`, and `tests` without a limit | A refused delivery is green | Nobody attacks; it hides errors | Two words |

- **Findings 1, 2 and 4 are one story.** The comment alone would run a command on an empty machine. With the key in `env` and `write-all`, the same line reaches the warehouse and the code. That is why it comes first.
- **A comment also starts the delivery.** [The documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#issue_comment) says that this event runs with the default branch. So `github.ref` is `refs/heads/main`, and the condition of `send` is true for any comment. act did not show this; when they differ, GitHub's documentation wins.
- **Remove before you repair.** The comment and the action could be repaired, with an environment variable and a commit. But the delivery does not need them, and code that does not exist needs no review.
- **Three jobs.** `tests` runs the code of a proposal and has no secret. `package` builds and has no secret. `send` has the key and runs no code of the project: it receives a file and checks it. The checksum finds a damaged file; it is not a signature.

Say also what was good: official actions had a full commit, the event for pull requests was the safe one, and `send` did not keep the token of checkout.

## What was left out

The file alone does not protect the key. The owner must create a new one, save it in the environment `warehouse`, allow only `main` there, add a reviewer, and delete the old secret of the repository and the old key of the warehouse. We could not see if the repository is public, who can write to it, or what the warehouse keeps in its logs. Those are questions for the owner, in the first lines of the review.

## Extensions

1. Look at the runs that a comment started, the changes made by the token, and the deliveries in the log of the warehouse. Compare them with your own commits. You cannot prove that nobody copied the key, and old logs may be gone. So replace it in any case, before you investigate.
2. In another file, without the key, with `permissions: {}` and the text in a variable of `env`, read as `"$BODY"`. First ask who reads that record: the comment is already in the issue.
3. To accept OIDC, as in [Short-Lived Credentials](../../../modules/m04/short-lived-credentials/README.md): each run proves its repository and its environment, and receives a key for minutes. If they cannot, ask for a key that only adds packages of this shop and has a last day.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
