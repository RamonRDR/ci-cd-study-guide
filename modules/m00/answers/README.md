# M00: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Why Automate

1. Solves it. The machine runs the tests at each change, and nobody needs to remember.
2. Solves it. The pipeline starts from what is in the repository, so the missing file makes it fail.
3. Does not solve it. The pipeline runs only the questions that someone wrote. After you write the test, it asks that question every time.
4. Helps in part. The record says what was published and by whom, as long as every release goes through the pipeline and the program reports its version.
5. Does not solve it. It makes the problem visible, but someone must find the cause. Repeating until it is green only hides it.

[Back to the lesson](../why-automate/README.md)

## Integration, Delivery and Deployment

1. Continuous integration only: "each pull request runs the tests, and we join several per day". There is no continuous delivery, because the release depends on one laptop and on steps done by hand.
2. Continuous integration and continuous delivery: each change becomes a tested package, ready to publish. The button is the decision of a person, so it is not continuous deployment.
3. It looks like continuous deployment, because everything on main is published. But nothing is checked, and branches of one month are not continuous integration. It publishes errors faster.

The first team should make the pipeline build and store the package. After that, the release no longer depends on one person's laptop, and the monthly rhythm can continue if the business wants it.

[Back to the lesson](../integration-delivery-deployment/README.md)

## The Stockline Project

The first pair shows 0 and the second shows 1.

1. The second command asks for the folder `test`, which does not exist. The message ends with "Start directory is not importable: 'test'".
2. Green for the first and red for the second. No test failed in the second case, because none ran. Red means that the step did not end well, and the log says why.
3. `python -m app.server`. It never ends by itself, so the pipeline would wait until its time limit. A pipeline starts the API in the background, checks it and stops it. A later module does this.

[Back to the lesson](../the-stockline-project/README.md)

## Your Practice Repository

1. Yes. The pipeline can only run the tests that are in the repository.
2. No. It is local data, created again at each use. The copied `.gitignore` already leaves it out.
3. No. Deleting the file tomorrow does not delete it from the history, and copies may already exist. A password that was published must be changed.
4. No. It is not yours to publish, even without prices. Invent the products.

The Actions tab has no run. GitHub only offers to configure a first workflow, because the repository has no pipeline file yet. The next lesson writes it.

[Back to the lesson](../practice-repository/README.md)

## Your First Workflow

- Without `pull_request`, the tests run only after the change is already on `main`. The check comes too late to stop an error.
- Without `permissions`, the job receives whatever the repository settings give. Today that is reading; if someone changes the setting, the job changes silently.
- Without `actions/checkout`, the machine has no code. The folder `tests` does not exist, and the last step fails with "Start directory is not importable: 'tests'".

The first two problems leave the run green, so nobody notices them. Only the third one turns it red. The repaired file is [here](../../../practice/m00/first-workflow/answer/tests.yml). Passing the checker does not prove that a workflow is secure.

[Back to the lesson](../first-workflow/README.md)

## Checking Workflows Locally

The three mistakes are `timeout-minute` without the final `s`, `needs: tests` when the job is called `test`, and `discover -s test` when the folder is called `tests`.

1. The wrong folder in `discover -s test`. For actionlint, a command is only text; it does not know the folders of your project.
2. Running the command. It ends with code 1 and says that `test` is not importable. The checker found it only because the exercise tells it which command to expect.
3. The repaired file is [here](../../../practice/m00/checking-workflows-locally/answer/tests.yml). Still not proven, for example: that a push starts it, that the runner can download the actions, that the permissions are enough, that the tests pass on that machine.

[Back to the lesson](../checking-workflows-locally/README.md)

## From a Failing Check to a Fix

Part one. The API starts to accept a movement of zero units, which means nothing. Two tests fail, with one cause:

```text
FAIL: test_errors (test_server.ServerTests.test_errors)
AssertionError: 201 != 422
FAIL: test_invalid (test_stock.CheckMovementTests.test_invalid) (data={'sku': 'A', 'change': 0})
AssertionError: InvalidMovement not raised
Ran 9 tests in 1.084s
FAILED (failures=2)
```

The first failure is seen from outside: the API answered 201 (created) instead of 422 (invalid). The second one points to the rule itself, and shows the data that passed: `'change': 0`. Return the condition, and both disappear together.

Part two. Remove `continue-on-error: true` from the job and `|| true` from the command. The [repaired file](../../../practice/m00/a-failing-check/answer/tests.yml) is the one from the previous lessons.

Each line hides the failure by itself. With only `|| true`, the command always ends with code 0, so the step never fails. With only `continue-on-error`, the job fails and the workflow still passes. The third problem of the checker disappears with the second: the expected command was not there alone.

[Back to the lesson](../a-failing-check/README.md)
