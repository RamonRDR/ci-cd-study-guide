# Rolling Back

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Return to the previous digest and prove that the service works again

## Prerequisites

[Checks After Deployment](../checks-after-deployment/README.md), with the jobs `staging` and `production` in `image.yml`.

## Concepts

The check says that production is bad. Now you have two ways: repair the program, or run the previous image again. The second is a rollback. It is usually faster, because that image already exists, was tested and worked an hour ago. You look for the cause later, without people waiting.

A rollback is a deployment, only with an old digest. So it needs the same things:

- **The exact image.** You find its digest in the summary of the last good deployment. This is the reason to record it.
- **The same door.** The environment, its approval and its concurrency group.
- **The same check.** "We went back" is an intention. "The old version answers and records a movement" is a proof.

A rollback changes the program and not the data. What the bad version recorded is still there, right or wrong.

## Examples

Prepare the way back before you need it. On a new branch, create `.github/workflows/rollback.yml`. A person writes the digest, so the first job checks its form before anybody is asked to approve:

```yaml
name: Rollback
run-name: Roll back production to ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.0
        type: string
        required: true

permissions:
  contents: read

jobs:
  request:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    outputs:
      image: ${{ steps.image.outputs.image }}
    steps:
      - name: Accept only sha256 and 64 characters
        env:
          DIGEST: ${{ inputs.digest }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"
```

The name of the image is fixed in the file, so only an image of your own repository can run. Then copy the job `production` of `image.yml` below it, with four changes:

1. `needs: request`.
2. `STOCKLINE_IMAGE` receives `${{ needs.request.outputs.image }}`.
3. `VERSION`, in the check, receives `${{ inputs.version }}`.
4. The title of the summary is "Rolled back in production".

Keep the group `stockline-production`. A rollback must not run beside a deployment.

## Expected results

The file ran three times with act, with the registry on our own machine. With a good digest and `0.2.0`:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

With the word `main` in place of the digest, "Accept only sha256 and 64 characters" failed, and `production` did not start. With a good digest and the version `0.1.0`, the image started and the check stopped it:

```text
ok  healthy
deployment refused: expected version 0.1.0, found {'version': '0.2.0'}
```

That is why the form asks for both. A long digest says nothing to a person, and the version shows that you copied the wrong line. In the page Deployments, this run appears with the newest commit of `main`, although the program is older. The summary has the true commit.

## Common errors

Running again the last good run of `image.yml`: it builds a new image, which nobody tested before. Deleting old images from the registry to save space: the way back disappears with them. Going back and joining the next change to `main` without removing the error: the next deployment brings it back. Trying the rollback for the first time on the bad day.

## Safety

An old image can have an old vulnerability. Before you go back, ask if the bad version closed one. If it did, going back opens it again, and a small correction may be the better way. The last lesson of this module is about that.

## Guided activity

Part one, on your machine. Create a bad version 0.2.1: in `app/__init__.py`, write `0.2.1`, and in `app/stock.py`, in the line with `INSERT INTO`, change `(sku, change))` to `(sku, change * 2))`. Build it, and undo the two changes:

```bash
docker build --tag stockline:bad .
git restore app
```

Deploy `stockline:local` as in the first lesson and record 10 bolts. Then deploy the bad version, record 5 more, and check. In PowerShell, give the variable its value with `$env:STOCKLINE_IMAGE = "stockline:bad"` and use `Invoke-RestMethod`:

```bash
export STOCKLINE_IMAGE=stockline:bad
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 5}'
python tools/check_deployment.py http://127.0.0.1:8090 0.2.1
```

Now go back to `stockline:local` and check that it answers 0.2.0. Before you open `/stock`, predict the number of bolts. Is it right? What do you do about it?

Part two. A colleague wrote a rollback "for emergencies". The file is vulnerable on purpose: do not copy it to a repository before you repair it. In the folder of the guide:

```bash
python practice/check.py m07/rolling-back
```

```text
Checking practice/m07/rolling-back/start/rollback.yml
problem: job request, step 1: text from outside inside the command: inputs.digest
problem: missing command: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
problem: jobs.request.steps.0.run: expected [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]], found echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@${{ inputs.digest }}" >> "$GITHUB_OUTPUT"
problem: jobs.production.environment: expected production, found (nothing)
problem: jobs.production.concurrency.group: expected stockline-production, found rollback
Result: 5 problem(s).
```

Say what each problem costs in a bad moment. Repair the file, run `docker compose down --volumes` and compare with the [answer](../answers/README.md#rolling-back).

## Summary

A rollback is a deployment of the previous digest, with the same approval and the same check. It brings the program back in minutes. The data stays, so look at what the bad version wrote.

## Navigation

[Guide](../../../README.md) · [Previous: Checks After Deployment](../checks-after-deployment/README.md) · [Next: Database Changes](../database-changes/README.md)
