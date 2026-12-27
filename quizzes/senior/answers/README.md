# Senior Quiz: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** D. Green, because `skipped` is not the word that it looks for

The condition looks for one word, `failure`, and the three results are `success`, `success` and `skipped`. The step does not run, and the job is green, although no database test ran. `always()` made `result` start, and it does not judge anything. A cancelled job would pass in the same way. Ask for what you want: every result must be `success`, and accept `skipped` for `postgres` only when `changes` says in a clear value that there is nothing to test.

**Lessons:** [Required Checks](../../../modules/m03/required-checks/README.md), [Job Dependencies](../../../modules/m02/job-dependencies/README.md)

## Question 2

**Answer:** A. Any workflow of the repository that declares that environment, from any branch

The condition of the cloud trusts a name, and the environment decides who may use that name. Without a rule for branches or reviewers, a person who can push a branch writes a workflow with `environment: production` and receives a valid token. The token does not prove that the code came from `main`: when the job has an environment, `sub` shows the environment in place of the branch. The repository is also in `sub`, so others stay out. Close the door in the environment, with allowed branches and an approval.

**Lessons:** [Short-Lived Credentials](../../../modules/m04/short-lived-credentials/README.md), [Environments and Approval](../../../modules/m07/environments-and-approval/README.md)

## Question 3

**Answer:** `refused`

The first call creates the page, and the second finds the same bytes and changes nothing. Then the code changes, the package has other bytes, and the third call refuses to replace what people may already have. It returns 1, so the step stops there, and `finished` never appears. This is the behavior that you want from a repeated release: free when nothing changed, and red when the same name would receive another content.

**Lessons:** [Repeatable Releases](../../../modules/m06/repeatable-releases/README.md)

## Question 4

**Answer:** C. As text from outside: accept only digits, and pass the value by `env`

For `pull_request`, GitHub uses the workflow file of the proposed change, so a stranger can decide everything that the artifact contains. It is data from outside that arrives in a job with a token that writes. If only digits are accepted and the value goes by `env`, the worst case is a false number. Bringing the code to measure again is the exact mistake that this division avoids. A checksum or a signature made in the first run speaks about where the file came from, not about its intention.

**Lessons:** [Pull Requests from Forks](../../../modules/m04/pull-requests-from-forks/README.md)

## Question 5

**Answer:** B. It is true: sign only on `main`, and verify with `--source-ref` too

The attestation told the truth: this repository made the file, from that branch. The question of the customer was too wide. Sign only what comes from `main`, and publish a verification command that also asks for the branch, because old signatures continue to be valid. A longer build does not change what was asked. Checksums and accounts also do not say from which branch a file came.

**Lessons:** [Provenance Attestations](../../../modules/m05/provenance-attestations/README.md)

## Question 6

**Answer:** C. Build once, pass the address when it starts, and promote that digest

The second image has another digest and no test ran on it. The base, a package or the argument itself can differ, and production is the first place where anyone sees it. If the address enters when the container starts, one digest passes through both places. A tag gives two images the same name and does not make them equal. Testing the second image before the approval is better than nothing, but there are still two files, and the difference between them stays inside the image.

**Lessons:** [Promoting the Same Artifact](../../../modules/m06/promoting-the-same-artifact/README.md)

## Question 7

**Answer:** `refused accepted`

The new column accepts being empty, so the expansion looks harmless. But the first insertion does not name its columns: it gives two values to a table that now has three, and the database refuses it. The second one names what it writes and does not notice the change. Before you add a column, look at how the version in production writes and reads. A `SELECT *` that expects two values has the same weakness.

**Lessons:** [Database Changes](../../../modules/m07/database-changes/README.md)

## Question 8

**Answer:** B. In two deliveries: one that only reads the value, and a later one that writes it

During a rolling deployment the two versions live together, so the first new copy that writes `reserved` breaks the old ones. A compatible table is not enough: the values are also an agreement between versions. First every copy learns to read the value, and only then someone writes it. This order also keeps the way back open. One copy at a time makes the bad period longer, blue-green still has both versions on the same rows, and a rollback leaves the rows that were already written.

**Lessons:** [Deployment Strategies](../../../modules/m07/deployment-strategies/README.md), [Database Changes](../../../modules/m07/database-changes/README.md)

## Question 9

**Answer:** True

Equal code does not give an equal image: a new build records other dates and another commit, and can receive another version of what it downloads. We built the image of Stockline twice from the same files, without the cache, and the identifiers were different. The revert repairs the future of `main`. To return now, run the previous digest, which was already tested and is the only one that really worked.

**Lessons:** [Rolling Back](../../../modules/m07/rolling-back/README.md), [Tags, Digests and Labels](../../../modules/m05/tags-digests-and-labels/README.md)

## Question 10

**Answer:** A. Declare an input in `deploy.yml`, and pass the value by `with`

A job with `uses` takes only a few keys, and `env` is not one of them. Moving `env` to the top of the caller makes the file valid, and that is worse: the variable does not cross to the called workflow, which receives an empty text without any error. A declared input is the contract between the two files, and with `required` a missing value stops the run. `secrets: inherit` would give every secret of the repository in order to pass a word that is not secret.

**Lessons:** [Reusable Workflows](../../../modules/m08/reusable-workflows/README.md)

## Question 11

**Answer:** `7`

Eight jobs of 20 seconds become eight whole minutes. The single job takes 15 seconds plus eight times 5, which is 55 seconds, so it costs one minute. The saving has a price: people wait 55 seconds and not 20, and the first failure stops the next checks unless you give them a condition. For checks this small, that is usually a good exchange. For long ones, it is not.

**Lessons:** [Usage and Cost](../../../modules/m08/usage-and-cost/README.md), [A Faster Pipeline](../../../modules/m03/a-faster-pipeline/README.md)

## Question 12

**Answer:** D. A named owner, or an outside monitor, that looks at the date of the last run

A workflow that does not start cannot say that it did not start. A step with `failure()`, a summary and a shorter interval all live inside the thing that stopped. The signal must come from outside: something or someone who expects a result by a date and complains when it does not come. A named person with a day in the calendar is enough for a small team, and an external monitor does the same work without depending on memory.

**Lessons:** [Keeping a Pipeline Alive](../../../modules/m08/keeping-a-pipeline-alive/README.md)

---

[Guide](../../../README.md) · [Back to the statements](../../../quizzes/senior/README.md)
