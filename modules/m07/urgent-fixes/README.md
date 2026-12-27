# Urgent Fixes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Take an urgent fix to production quickly without skipping the checks that matter

## Prerequisites

[Deployment Strategies](../deployment-strategies/README.md), with `image.yml` deploying to `staging` and `production`, and `rollback.yml`.

## Concepts

Production has an error that hurts people now. First ask: did it arrive with the last deployment? Then go back, and correct with calm. An urgent fix is for when going back does not help: the error is old, the database already changed, or the previous version has a worse problem.

If `main` is ready to go to production, make the fix there, as always. If it has work that is not ready, start a small branch from the commit that is running in production, for example `hotfix/0.2.1`. The branch has production and one correction, and nothing else.

Urgency can shorten the wait, never the proof:

| You may shorten | You never skip |
|---|---|
| The size: one correction, without cleaning | The tests |
| The wait for a reviewer: call one now | A second person who reads the diff, if you have a team |
| A wait timer, and the hour of the week | Staging with the same image, and the approval |
| The long explanation, which comes tomorrow | The check after the deployment, and the record |

## Examples

The path must exist before the bad day. In `image.yml`, by pull request:

1. In `on.push`, write `branches: [main, "hotfix/*"]`.
2. In the job `image`, after the checkout, run the tests. Until now they ran only in `tests.yml`, and what protected `main` was the ruleset. This branch does not have that protection.

```yaml
      - name: Run the tests
        run: python3 -W error -m unittest discover -s tests
```

3. The job `publish` accepts the two kinds of branch:

```yaml
    if: github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/')
```

4. Its last step becomes two. The tag `main` moves only on `main`, and the digest is always recorded:

```yaml
      - name: Move the tag main
        if: github.ref == 'refs/heads/main'
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
      - name: Record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

In Settings, add the branch `hotfix/*` to the environments `staging` and `production`. On the bad day, take the commit from the summary of the last deployment, in place of `COMMIT`:

```bash
git switch -c hotfix/0.2.1 COMMIT
```

Correct the error with a test, raise the version, write the note, and push the branch. Open the pull request to `main` in the same moment: it shows the diff to who approves, runs `result`, and brings the fix back. After that merge, `main` deploys to staging and waits for you at production: do not approve it before its unfinished work is ready. The tag v0.2.1 goes on the commit of the fix.

## Expected results

The new `image.yml` ran with act on a branch `hotfix/0.2.1`, with the registry on our own machine. The four jobs ran. "Move the tag main" was skipped, and staging and production received the digest of the new commit. act does not ask for approval and does not know the rules of the environments, so that part comes from the documentation.

## Common errors

Starting from a commit older than your deployment jobs, such as the tag v0.2.0: the branch brings its own old `image.yml`, and nothing is deployed. Putting "one more small thing" in the branch: if something breaks, you do not know which of the two did it. Forgetting to bring the fix to `main`: the next normal deployment brings the error back. If the pull request has a conflict, its checks [do not run](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) until you solve it.

## Safety

Whoever wants to pass bad code uses the word "urgent". That is why the fast path has the same approval, and no secret button. If the rules must really be skipped one day, an administrator does it in the open, writes why, and the team reads it the next day.

## Guided activity

Part one, only with Git, in a new empty folder. On Windows, use Git Bash. `main` has an unfinished screen, and production has an error in the limit:

```bash
git init --initial-branch=main urgent
cd urgent
echo "limit = 100" > stock.txt
git add stock.txt
git commit -m "release in production"
git tag production-now
echo "new screen, not finished" > screen.txt
git add screen.txt
git commit -m "start the new screen"
git switch -c hotfix/0.2.1 production-now
echo "limit = 1000" > stock.txt
git commit -am "fix the limit"
```

1. Predict which files exist now, and the output of `git diff --stat production-now`. Then look.
2. Which limit does `main` have? What happens at the next normal deployment? Correct it with `git switch main` and `git merge --no-edit hotfix/0.2.1`, and look at the files again. In your real repository, this step is the pull request.

Part two. After a bad night, a team added a "hurry" option. In the folder of the guide:

```bash
python practice/check.py m07/urgent-fixes
```

```text
Checking practice/m07/urgent-fixes/start/image.yml
problem: on.workflow_dispatch: expected (nothing), found {"inputs": {"hurry": {"description": "Skip what takes time", "type": "boolean"}}}
problem: jobs.image.steps.1.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.publish.if: expected github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/'), found (nothing)
problem: jobs.publish.steps.4.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.staging.steps.3.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.production.needs: expected ["image", "publish", "staging"], found ["image", "publish"]
problem: jobs.production.environment: expected production, found (nothing)
Result: 7 problem(s).
```

Which of the seven save time, and how much? Which one lets a branch of any person reach production? Repair the file, delete the folder `urgent` and compare with the [answer](../answers/README.md#urgent-fixes).

## Summary

Go back if you can. If not, start from what runs in production, correct one thing and use the same path: tests, one image, staging, approval, check. Then bring the fix to `main` on the same day.

## Navigation

[Guide](../../../README.md) · [Previous: Deployment Strategies](../deployment-strategies/README.md)
