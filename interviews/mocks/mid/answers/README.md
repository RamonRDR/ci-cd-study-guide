# Mid-level Mock Interview: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Stage 1: Red, and nobody changed the code

If the code did not change, something around it did. I open the last green run and the first red one side by side, and I compare from cheap to expensive: the commit, the image and versions in "Set up job", the packages that were installed, then the variables, the services outside and, at the end, time itself.

You already told me that the commit, Python and the packages are equal, so I read the failure. The test expected `on time` and received `late` for a fixed date, December 24. The machine is healthy. The only thing that moved is the calendar: the test compares a date written in the file with today. On the 24th it was still true, and since the 25th it is false.

My evidence is the date in the test and the dates of the two runs. To confirm, I would give the function a chosen day and see both results on my machine, with nothing else changed.

The repair is to stop asking the clock inside the rule. The function receives the current day as a value, and the test gives it a fixed one. Then I add the limit cases: the same day and the day after. Moving the date to 2027 would make it green and repeat this conversation in a year. Running it again would change nothing, because tomorrow is even later.

If the images had been different, I would test that suspect first, by fixing the label in a branch.

**Rubric**

- Compares the last green run with the first red one, in a clear order
- Names the usual suspects: image, versions, packages, outside services and time
- Finds the fixed date compared with today, and points to the evidence
- Confirms the cause by changing one thing
- Repairs the design, and does not only move the date

## Stage 2: Review of a diff

I start with what the change wants: a second run must not fail. That is a good aim. But the checks are green because a pull request does not run the release, so green says nothing here.

The most serious line is `|| true`. It does accept a second run, and it also accepts everything else: no permission, no network, a missing file. We would see a green release with no page. I would block the merge for this.

Second, `needs: package` in place of `smoke`. The release no longer waits for the job that starts the package, so a file that does not run can reach the users. It has no relation with the original problem.

Third, `contents: write` moved to the top. Now the job that runs our code and our dependencies can write to the repository. It should go back to the job `release` only.

Fourth, `${{ github.ref_name }}` inside `run`. The name of a tag is text that a person chooses, and there it becomes part of the script. `"$TAG"` was right. And without `--draft` and `--verify-tag`, the page is public at once, and nobody reads the notes first.

What I would propose is to solve the real case. Before acting, look at what exists for the tag. If there is nothing, create the draft. If there is a draft, send the files again with `--clobber`. If it is published, compare the files: equal is fine, different is an error, and nothing changes. I would try the three cases with a test tag in a practice repository, and I would offer to write it together, because the author found a real problem.

**Rubric**

- Says that green checks do not prove a release workflow
- Blocks `|| true` and explains which failures it hides
- Finds the lost dependency on `smoke` and the wider permission
- Finds the text of the tag inside the script and the missing draft
- Proposes a repeatable release that looks at the state first

## Stage 3: Twenty-five minutes

People wait for the longest path. Here everything is one path: 1 plus 11 plus 5 plus 8 is 25 minutes. So before I make anything faster, I ask which waits are real.

The tests use nothing from `lint`, and the tests with PostgreSQL use nothing from `test`. The image also does not need them in order to be built; it is the publication that must wait. If the four start together, the total becomes the slowest one, 11 minutes, and no check was removed. It also shows all the errors at once. The price is that a style error no longer stops the other jobs, so a bad commit uses more machine time.

Now the longest path is `test`, and more than a third of it is installation, 4 of 11 minutes. I would look at the cache: maybe the key changes at every run. If the installation goes to about 1 minute, `test` takes 8, the same as the image. That number is a hope until I measure it.

After that, both must improve to gain anything. I would ask for the slowest tests with `--durations`, because often a few of them only wait. And I would measure some runs before and after, not one. I would leave a job `result` that needs the four, so the required check stays the same, and I would not remove tests to win minutes without saying which risk we accept.

**Rubric**

- Adds up the longest path before choosing a repair
- Removes the waits that no job needs, and gives the new total of 11 minutes
- Looks at the installation and the cache next, and recalculates the longest path
- Names a cost of running in parallel
- Measures several runs and removes no check in silence

## Stage 4: A secret in a log

I treat the password as known by strangers from yesterday on. Base64 is a way of writing, not protection.

First, I make it useless: I create a new password in the warehouse system and disable the old one. If I do not have that access, I call the person who has it, now. Deleting the log comes second, because copies may already exist. If changing it stops something in production, I say that aloud, and we choose a short stop over an open door. Then I save the new value as the secret and see one normal run work.

Second, I reduce what is still visible. I note the address and the time of the run, for the investigation, and I delete its log. I look for other runs of the same step, because it may have printed the value more than once.

Third, I ask if it was used: the access records of the warehouse from that hour until the change, and what that account could do. I write it with times and tell the responsible person, also if I find nothing.

Afterwards I repair the cause. The debug line goes away, only the step that needs the secret receives it, and it is an environment secret if only production uses it. To verify that a secret arrived, a step can say "present" and never show it. A narrower account limits the next accident, and where the system accepts it, a short access by OIDC leaves no password to leak. I would tell the story to the team without blaming anyone: the lesson is that hiding by GitHub works for the exact text, not for its copies.

**Rubric**

- Changes the password first, and deletes the log later
- Knows that base64 and masking do not protect it
- Looks for use between the leak and the change, and for other logs
- Tells the responsible person, with times and facts
- Prevents the next one: fewer steps with the secret, a narrower account or OIDC

## Stage 5: A check that people dislike

I would first agree on the question. It is not "do we like this job?", but "what do we lose without it, and what does it cost?".

For the value, I would look at the last months: did this job ever find an error that Ubuntu did not? Differences in paths and line endings are typical. For the cost, I count the two false failures, the minutes that people waited, and the time to understand each one. I bring this in a short list, so we do not vote on a feeling.

Two customers use Windows, so deleting it means that they become our test. I would say that clearly to the person who speaks with them, because it is a product decision too.

Between "required" and "deleted" there are other places. We can run the Windows job on each change of `main` and every week, and keep it out of the required check, with one person who looks at the result. Or we keep it required and repair the cause, if both failures have the same one. I would propose the first for one month, with a date to review the numbers.

If the team decides to delete it anyway, I accept, and I ask that we write the decision and tell the customers that Windows is no longer tested. What I want to avoid is the middle: a red job that everybody learns to ignore.

**Rubric**

- Turns the opinion into value against cost, with data
- Remembers the two customers and who speaks for them
- Offers a middle option with an owner and a date to review
- Accepts a decision against the own opinion, and writes it down

**Lessons:** [Reading a Failed Run](../../../../modules/m08/reading-a-failed-run/README.md), [Works Locally, Fails in CI](../../../../modules/m08/works-locally-fails-in-ci/README.md), [A Faster Pipeline](../../../../modules/m03/a-faster-pipeline/README.md), [Secrets](../../../../modules/m04/secrets/README.md), [Script Injection](../../../../modules/m04/script-injection/README.md), [Repeatable Releases](../../../../modules/m06/repeatable-releases/README.md), [A Release from a Tag](../../../../modules/m06/release-from-a-tag/README.md)

---

[Guide](../../../../README.md) · [Back to the statements](../../../../interviews/mocks/mid/README.md)
