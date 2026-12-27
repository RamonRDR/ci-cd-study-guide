# Technical Interview Questions: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**What is the difference between an output, a cache and an artifact? Give one use for each.**

I ask one question first: what do I lose if it disappears?

An output is a short text that one step or job gives to the next ones, such as a version number or a digest. If it disappears, I run the job again. A cache keeps files that I can get again, normally downloaded packages, and later runs use it. If it disappears, the next run is slower and the result is the same. An artifact is a file that this run produced, such as a package or the log of a failure. Later jobs and people use it. If it disappears, it is lost.

For example, in a small API I passed the image digest as an output, kept the pip downloads in a cache, and sent the built package as an artifact, so that the next job tested that same file.

A cache can vanish at any moment, so nothing correct may depend on it. And an artifact has a retention limit, so a version that customers need goes to a release or a registry.

**Rubric**

- Says what each one carries: a short text, files that can be obtained again, files that the run produced
- Explains what happens when each one disappears
- Gives a concrete use for each
- Warns that a cache must not deliver a result, or that an artifact is not an archive

**Lessons:** [What to Keep from a Run](../../../modules/m05/what-to-keep/README.md), [Caching Dependencies](../../../modules/m03/caching-dependencies/README.md), [Step and Job Outputs](../../../modules/m02/step-and-job-outputs/README.md)

## Question 2

**A pull request has a green check. What does that prove, and what does it not prove?**

It proves that the commands of the workflow ended with code zero, on that machine, for the merge of that commit with the base branch at that moment.

So its value depends on the commands. If the tests cover the change, green is good evidence. If somebody ran only one test with a filter, or all the tests were skipped, green says almost nothing. That is why I also open the log once and look at the number of tests, not only at the color.

There are also things that no check of this kind can prove: that the rule is what the business wants, that nobody will use the API in another way, or that the service will work with the configuration of production.

For example, I once reviewed a change of a discount that was green, and the test repeated the same wrong formula as the code.

I use green as the permission to start a review, not as the review. In a small text correction that can be enough; in a payment rule, never.

**Rubric**

- Ties the color to the exit code of the commands
- Mentions a green that says little: skipped, filtered or missing tests
- Names something outside the check, such as the business rule or production
- Says how the green fits with a human review, depending on the risk

**Lessons:** [Tests in the Pipeline](../../../modules/m03/tests-in-the-pipeline/README.md), [Why Automate](../../../modules/m00/why-automate/README.md), [Coverage and Reports](../../../modules/m03/coverage-and-reports/README.md)

## Question 3

**A job of your pull request is red. Do you run it again or change something first?**

I read before I press anything. The log of the first error decides.

If the message is about something outside the code, such as a download that timed out or a service that answered 503, running it again is reasonable, once.

If the message compares two values, or says that a file is missing, a second run teaches nothing. I reproduce it on my machine with the same command, find the cause and send a correction.

The difficult case is the test that fails and then passes with the same commit. Green on the second attempt does not mean that the problem is gone. It means that the check is unstable. For example, I had a test that depended on the order of a list. I wrote down the failure in the pull request, with the link of the first attempt, and sorted the list in the test.

I may merge after a rerun in an urgent moment, but I open an issue for the unstable test, because a team that learns to press the button stops believing in red.

**Rubric**

- Reads the first error before deciding
- Separates an external failure from a failure of the code, with an example
- Says that a second green attempt proves instability, not correctness
- Leaves a record of the failure or repairs the unstable check

**Lessons:** [Reruns and Flaky Checks](../../../modules/m08/reruns-and-flaky-checks/README.md), [Reading a Failed Run](../../../modules/m08/reading-a-failed-run/README.md)

## Question 4

**How do you choose the events that start a workflow of tests?**

I start from the moment when someone needs the answer. For tests there are two: before a change enters, and after it is on the main branch.

So my usual file has `pull_request`, and `push` only for `main`. The first one tests the merge of the change with the base, and it also works for forks. The second one tests what really arrived, because two good changes can break each other. If I write `push` without a branch, each commit of a pull request from the same repository starts two runs that say almost the same.

A filter of paths saves time, but if the check is required, a pull request that touches only the documentation waits forever for a check that never reports.

A schedule makes sense when something outside can break the project without any commit, such as a new version of Python. Once a week was enough in a small API of mine.

For a slow suite I would decide differently: the fast tests in each pull request, and the slow ones on `main` or at night.

**Rubric**

- Uses the pull request and the main branch, with a reason for each
- Notices the double run of `push` and `pull_request`
- Knows the conflict between a filter and a required check
- Says when a schedule or a slower suite changes the decision

**Lessons:** [Events and Filters](../../../modules/m01/events-and-filters/README.md), [Required Checks](../../../modules/m03/required-checks/README.md), [Usage and Cost](../../../modules/m08/usage-and-cost/README.md)

## Question 5

**A workflow only runs tests. Why would you still write `permissions` in it?**

Because the job receives a token even if I never use it, and every step runs beside it. A test job is exactly the place where a lot of code from other people runs: the packages, the actions, the code of the pull request itself.

If I write nothing, the token has what the settings of the repository or of the organization give. I cannot see it in the file, and someone can change it tomorrow without a commit. With `contents: read` in the file, the decision is visible, it goes through review, and every permission that I did not write becomes none.

For example, imagine that a test tool brings a bad version of a library. With a token that reads a public repository, it finds almost nothing.

When another job needs more, I give it only there. A job that opens an issue receives `issues: write`, and the test job stays as it was.

It is not a complete protection. The same job may still have secrets or network access, so I also check those.

**Rubric**

- Knows that the job receives a token even when it does not use it
- Explains that the test job runs code from other people
- Compares a visible list with a default that can change
- Gives extra permission only to the job that needs it, and admits the limits

**Lessons:** [Token Permissions](../../../modules/m04/token-permissions/README.md), [What a Pipeline Can Reach](../../../modules/m04/what-a-pipeline-can-reach/README.md)

## Question 6

**When do you put work in one job, and when do you split it into several?**

A job is one machine. That gives me the rule: work that shares files and must happen in order stays together, and work that can happen separately can be split.

I split for three reasons. The first is time: lint and tests do not need each other, so they run side by side and I see both answers. The second is permission: the job that publishes can write, and the one that runs the tests should not. The third is the machine: a check on Windows needs its own.

Splitting has a cost. Each job starts from zero, downloads the code and installs the packages again. A file does not travel with `needs`; I must send it as an artifact.

For example, I had a job that linted, tested and built. When the style was wrong, nobody saw the failing tests, because the job stopped before. I separated the lint, and left the test and the build together, since the build took three seconds.

If the same work grows to ten minutes, I measure again.

**Rubric**

- Knows that each job has its own machine and that files do not pass by `needs`
- Gives two good reasons to split, such as time and permission
- Names the cost of splitting
- Decides with a measure or an example, not with a fixed rule

**Lessons:** [Job Dependencies](../../../modules/m02/job-dependencies/README.md), [A Faster Pipeline](../../../modules/m03/a-faster-pipeline/README.md), [Jobs and Runners](../../../modules/m01/jobs-and-runners/README.md)

## Question 7

**What does it mean to pin a dependency of a pipeline, and what does pinning not solve?**

To pin is to write exactly what will run, so that the same commit gives the same run next month. A pipeline has several kinds of dependency, and each one is fixed in its own way: an action by the full commit SHA, a Python package by version and hash, a container image by digest.

It solves surprises. For example, a formatter without a version once received a new default rule, and every pull request of the team became red on the same morning, without any change of ours. With the version in a file, that update would have arrived in one pull request, with its own discussion.

It does not solve quality. The hash says that the file is the one that I recorded, not that it is good. It also does not cover everything: the runner image `ubuntu-latest` still moves.

A fixed version stays old, with its known security problems, until someone changes it. So I only pin together with a routine of updates, for example Dependabot once a week and a person who reads what changed.

**Rubric**

- Explains that pinning makes the same commit run the same things
- Gives the right form for two kinds: SHA, version with hash, or digest
- Says that a fixed file can still be bad
- Joins pinning with a routine of updates

**Lessons:** [Installing Dependencies](../../../modules/m03/installing-dependencies/README.md), [Pinning Actions](../../../modules/m04/pinning-actions/README.md), [Using Actions](../../../modules/m01/using-actions/README.md)

## Question 8

**The tests pass on your machine and fail in the pipeline. How do you investigate?**

I treat both results as true. The code is the same, so the cause is a difference between the two places, and my work is to find which one matters.

I go from cheap to expensive. First, is it the same commit and the same command? Then `git status`: a file that I created and never added exists only for me. Next, the names: Linux separates `Report.py` from `report.py`, and my laptop may not. After that, the versions of the language and of the packages, and the variables that I defined months ago. At the end, what is outside: the time zone, the network, the order of the tests.

A difference is only a suspect. I change that one thing on my side and see if I get the same message. For example, a test of mine read a file with accents. It failed in CI, and I suspected the version of Python. It was the encoding of the system. I ran it with the other encoding and saw the same error, so I wrote the encoding in the code.

**Rubric**

- Accepts that both results are real and looks for a difference
- Follows an order, from cheap checks to expensive ones
- Proves the cause by changing one thing at a time
- Repairs the cause or leaves evidence for the next failure

**Lessons:** [Works Locally, Fails in CI](../../../modules/m08/works-locally-fails-in-ci/README.md), [The Stockline Project](../../../modules/m00/the-stockline-project/README.md)

## Question 9

**Would you deploy an image by its tag or by its digest? Why?**

By digest. A tag is a name that someone can move, and a digest is calculated from the content, so it always means the same image.

Staging tests `api:main` at ten, someone merges at ten past, and production asks for `api:main` at half past. Production runs an image that staging never saw, and both pages say `main`. With a digest passed from the job that published to the jobs that deploy, that cannot happen.

If the summary of each deployment has the digest, I can go back to exactly the image that worked yesterday.

I do not throw the tags away. A person cannot read a digest, so I use `1.4.2` to find and to talk about a version, and a label inside the image to reach the commit.

There are cases where a tag is acceptable: a demonstration, or a registry that refuses to move a tag that exists. And a digest has a cost: the deployment does not receive a corrected base image by itself, so I need a routine that builds and deploys again.

**Rubric**

- Explains that a tag can move and a digest cannot
- Gives a concrete case in which two environments run different images
- Keeps a use for tags and labels
- Connects the digest to the rollback, or names the cost of fixed images

**Lessons:** [Tags, Digests and Labels](../../../modules/m05/tags-digests-and-labels/README.md), [Deploying to Staging](../../../modules/m07/deploying-to-staging/README.md), [Promoting the Same Artifact](../../../modules/m06/promoting-the-same-artifact/README.md)

## Question 10

**A pull request was merged although its tests never ran, and the repository has a required check. How is that possible, and how do you close the door?**

The rule knows a name and a result, not my intention. A job that is skipped does not count as a failure, so it can satisfy a required check. The usual way is a chain: `lint` fails, the job `test` needs `lint` and is skipped, and the ruleset that requires only `test` sees nothing red. An `if` with a wrong condition gives the same effect.

I would confirm it on the page of that commit before changing anything: which checks reported, and with which result. Another explanation is a person in the bypass list, and that is a conversation, not a change in the file.

To close the door, I create one final job that needs all the others, runs with `always()`, and fails unless every result is `success`. The ruleset requires only that name.

If someone adds a job and forgets it in `needs`, nobody requires it, so I look at that list in review. And I do not put a filter of paths on this workflow, because then the check never reports and correct changes stay blocked.

**Rubric**

- Knows that a skipped job can satisfy a required check
- Looks at the evidence of that commit and considers the bypass
- Proposes one final job that tests every result
- Names a limit: a job missing in `needs`, or a filter that blocks forever

**Lessons:** [Required Checks](../../../modules/m03/required-checks/README.md), [Job Dependencies](../../../modules/m02/job-dependencies/README.md)

## Question 11

**When do you write a composite action, and when a reusable workflow?**

I look at what repeats. If it is a few steps inside different jobs, a composite action. If it is the whole job, with its machine, its time limit and its permissions, a reusable workflow.

For example, in one project the lint and the database jobs both prepared Python and installed a list of packages. That was a composite action with one input. In another case three services ran exactly the same check of the image. That was a reusable workflow, called once by each service.

A composite action runs in my job, with my token and my disk, and I see it as one step in the log. It cannot choose a runner or read secrets by itself. A reusable workflow has its own jobs, declares its inputs and its secrets, and never receives more permission than the caller gave.

Before both, I ask if I need either one. A shared file saves editing, but a mistake in it breaks everyone at the same time. I extract when the copies must change together and somebody already forgot one.

**Rubric**

- Separates repeated steps from a repeated job
- Knows who chooses the machine, the permissions and the secrets in each
- Gives one real example of each
- Considers not extracting, and the risk of a shared file

**Lessons:** [Composite Actions](../../../modules/m08/composite-actions/README.md), [Reusable Workflows](../../../modules/m08/reusable-workflows/README.md)

## Question 12

**Your API uses PostgreSQL. In the pipeline, do you test with a fake, with SQLite or with a real server?**

I use more than one, because they answer different questions.

Most tests are about rules: a quantity cannot be zero, a name has a maximum size. They do not need a database, so I test the function directly.

For what depends on the server, only the real one is evidence: locks, types, constraints, the text of the SQL. I had a test of two simultaneous withdrawals that passed on SQLite and failed on PostgreSQL, because each one locks in its own way.

In GitHub Actions the real server is cheap: a service container, with the same major version as production, a fixed digest and a health check, so that the first step waits until it answers.

What I avoid is a shared test database. Two runs change the same rows, the failures look random, and a password must exist in the pipeline.

The proportion depends on the program. If it is almost only queries, more tests go to the real server. A fake I keep for systems that I cannot start, such as a payment company.

**Rubric**

- Separates tests of rules from tests that depend on the server
- Gives a behavior in which SQLite and PostgreSQL differ
- Describes a disposable service with a fixed version and a health check
- Explains the danger of a shared database, or says what a fake is good for

**Lessons:** [Service Containers](../../../modules/m03/service-containers/README.md), [Updating Dependencies](../../../modules/m04/updating-dependencies/README.md), [Tests in the Pipeline](../../../modules/m03/tests-in-the-pipeline/README.md)

## Question 13

**A job must reach an external system to deploy. How do you give it access?**

My first question is if the other system accepts OpenID Connect. If it does, I store no key. The job asks GitHub for a signed identity, the other system compares it with a condition that I wrote, and gives an access that lasts some minutes.

The care moves to the condition. It must name my repository and the environment `production`. A condition that checks only the branch would accept a job of any repository that has a `main`.

If the system accepts only a key, I store it as a secret of the environment, not of the repository. I create one key only for this use, with the least access, pass it by `env` to one step, and write down who changes it and when.

For example, in a project the same key deployed and read the billing reports. When a person left the team, we had to change it in four places on the same day.

Masking in the log is only a safety net. For a hobby project with one harmless service, a simple secret can be enough.

**Rubric**

- Prefers a temporary access with OpenID Connect and explains why
- Writes a condition that names the repository and the environment
- Limits a stored key: environment, one step, least access, one purpose
- Has a plan to change the key and does not trust only the masking

**Lessons:** [Secrets](../../../modules/m04/secrets/README.md), [Short-Lived Credentials](../../../modules/m04/short-lived-credentials/README.md), [Environments and Approval](../../../modules/m07/environments-and-approval/README.md)

## Question 14

**Two people merge within one minute. What can go wrong in the pipeline, and how do you control it?**

I separate what can be repeated from what changes the world.

Two test runs together do no harm. In a pull request I even cancel the old run when a new commit arrives, because nobody will read it.

Two deployments together are dangerous. They can change the same server in an order that nobody chose, and the older version can finish last. So the job that deploys has a concurrency group with the name of the environment, and never cancels the one that is running.

With the default rule, one runs and only the newest waits. The version in the middle is skipped, and that is usually fine, because the last one contains it.

A case that I saw: the group had the same name for the whole repository, with cancellation, and opening a pull request stopped a deployment. The name of the group decides who competes with whom, so I read it with that question.

There is also the code: two good changes can break each other, so the tests run again on `main`.

**Rubric**

- Separates tests, which can be cancelled, from deployments, which cannot
- Uses one group for each environment, without cancellation
- Knows that a version that waits can be replaced by a newer one
- Remembers the conflict in the code, or gives a case of a wrong group name

**Lessons:** [Concurrency](../../../modules/m02/concurrency/README.md), [Environments and Approval](../../../modules/m07/environments-and-approval/README.md)

## Question 15

**A release job failed halfway. Can you simply run it again?**

Only if the job was written for that. A second run starts with the same commit and the same tag, but it does not erase what the first attempt left.

So before I press anything, I look at the state. Does the release exist? Is it a draft? Which files does it have? If nothing exists or only a draft, repeating is safe, because nobody has downloaded it. If it is already published, I must not change a file.

What I want is a job that asks the same questions by itself. It creates the draft only if there is none, sends all the files again while it is a draft, and compares when it is published.

For example, a job of ours failed between two uploads because of the network. The second run tried to create the release again and stopped with an error, so a person finished it by hand and forgot the checksums.

This depends on the destination. Some package registries never accept the same version twice, and then the honest way is a new number.

**Rubric**

- Looks at what the first attempt left before repeating
- Separates a draft from a published release
- Describes steps that ensure a state, not steps that only create
- Knows when a new version is the right answer

**Lessons:** [Repeatable Releases](../../../modules/m06/repeatable-releases/README.md), [Correcting a Release](../../../modules/m06/correcting-a-release/README.md), [A Release from a Tag](../../../modules/m06/release-from-a-tag/README.md)

## Question 16

**You want to add a linter to an old project, and it finds four thousand problems. What do you do?**

I do not make it required on the first day, and I do not leave it as a permanent warning either.

I start with the few rules that find real errors, such as a name that does not exist, and I leave the style rules out. Usually that reduces thousands to dozens. I correct those dozens in one pull request, and only then I make the check required. From that day the project cannot get worse.

A formatter can rewrite everything at once, so I do it in a single commit with no other change, on a day that I agreed with the people who have open branches.

Then I add rules one by one. In a project of this kind we added one group each two weeks, and each pull request was small enough to review.

If something must be tolerated for some time, I write the list of old problems or a date, so that the exception has an end.

In a program that will be turned off in six months, I would do only the first part.

**Rubric**

- Starts with few rules that find real errors
- Makes the check required only after it is clean
- Separates the large change of format from the other changes
- Gives an end to each exception, or adapts the effort to the project

**Lessons:** [Linting and Formatting](../../../modules/m03/linting-and-formatting/README.md), [Timeouts and Failures](../../../modules/m02/timeouts-and-failures/README.md), [Required Checks](../../../modules/m03/required-checks/README.md)

## Question 17

**Production is bad after a deployment. Do you roll back or fix forward?**

My default is to roll back. The previous image exists, was tested and worked this morning, so it gives people their service back in minutes, while I still do not know the cause.

But I ask two questions. Did the problem arrive with this deployment? If it is two months old, going back one version does nothing. Can the previous version still read the data? If the new one removed a column, or wrote a format that the old one does not know, going back breaks it in another way.

If any answer is bad, I fix forward: a small branch from what is running, one correction, the same tests and the same approval.

In one incident the new version recorded some amounts twice. We went back in five minutes, and that was the easy half. The wrong rows were still there, so we listed what had been written between the two deployments and corrected it with new entries.

In both cases I run the same check after the deployment, because an intention to be back is not a proof.

**Rubric**

- Has a default with a reason: people first, the cause later
- Names conditions in which going back does not help or breaks the data
- Knows that a rollback does not correct what was written
- Keeps the tests, the approval and the check in both ways

**Lessons:** [Rolling Back](../../../modules/m07/rolling-back/README.md), [Urgent Fixes](../../../modules/m07/urgent-fixes/README.md), [Database Changes](../../../modules/m07/database-changes/README.md)

## Question 18

**A developer wants to use a third-party action that saves twenty lines. How do you decide if you trust it?**

I ask what it would reach in the job where it will run. In a job that only reads a public repository, a bad action can waste my time. In the one that publishes, it can deliver something to our customers.

Then I look at the action. Who maintains it, when was the last version, does the code do what the description says, does it download other programs or call other actions by tag?

If the twenty lines are a command that we understand, I prefer them.

If I accept, I limit it: full commit SHA, only the permissions of that job, no secret in the job if possible, and a routine that shows what changes in each new version.

For example, we refused an action that commented the coverage. It wanted write access in the job of the tests.

For an organization, one decision per person does not scale. I would keep a list of approved actions with an owner, and a quick way to ask for a new one, or people will copy the code without telling anyone.

**Rubric**

- Starts from what the action would reach in that job
- Looks at the author, the code and what it brings with it
- Compares with writing the lines, with the cost of each side
- Limits it after accepting: SHA, permissions, updates and an owner

**Lessons:** [Pinning Actions](../../../modules/m04/pinning-actions/README.md), [What a Pipeline Can Reach](../../../modules/m04/what-a-pipeline-can-reach/README.md), [Updating Dependencies](../../../modules/m04/updating-dependencies/README.md), [Using Actions](../../../modules/m01/using-actions/README.md)

## Question 19

**The pipeline takes forty minutes and the bill is growing. What do you cut, and what do you refuse to cut?**

Time and money are two problems, so I measure both before I cut.

First I remove work that gives no information: the same commit tested by two events, old runs of a pull request, a schedule that tests an unchanged branch every hour, dependencies downloaded again.

The large matrix runs with each merge or at night, and the pull request keeps the combinations that our users really have.

Only after that do I discuss removing a check. I ask what it found in the last year and what an error there would cost. In one team a slow browser suite had found two problems in twelve months, both in the payment page. We kept the payment tests in the pull request and moved the rest to the night.

I refuse to cut the tests of money and data, the check after the deployment and the time limits.

It is a trade, so I say it aloud: a night suite means that we can learn of an error one day later. The team must accept that, not only me.

**Rubric**

- Measures time and cost separately before deciding
- Removes repeated work before removing checks
- Judges a check by what it finds and by the cost of the error
- Says what confidence is lost and who accepts it

**Lessons:** [Usage and Cost](../../../modules/m08/usage-and-cost/README.md), [A Faster Pipeline](../../../modules/m03/a-faster-pipeline/README.md), [Matrix Builds](../../../modules/m02/matrix-builds/README.md)

## Question 20

**A new version needs to rename a column that the running version uses. How do you deliver it?**

I do not rename it. In the second of the rename, the version that is running stops, and the way back disappears too.

First I add the new column, empty. Then a version that writes both and still reads the old one. When no older copy is running, I fill the past rows in small groups and compare the counts. The next version reads the new column and still writes both. Only when I am sure that I will not return do I stop writing the old column and, later, remove it.

If the old column is mandatory, the version that stops writing it fails, so I relax that rule before.

In a real case with an orders table, the filling took three hours, and we did it on a normal morning, because nobody noticed it.

It is five deployments in place of one, so I first ask if the rename is worth it. And in an internal tool with a maintenance window, one stop of ten minutes, with a tested backup, is simpler and honest.

**Rubric**

- Explains why a direct rename breaks the running version and the way back
- Orders the steps: add, write both, fill, read the new one, remove
- Names a practical danger, such as a mandatory column or a lock
- Compares the cost with an announced stop or with not renaming

**Lessons:** [Database Changes](../../../modules/m07/database-changes/README.md), [Rolling Back](../../../modules/m07/rolling-back/README.md)

## Question 21

**How do you choose between recreate, rolling, blue-green and canary?**

I start from three facts, not from the names. Can the service stop? What do I doubt about this version? And can two versions work together on the same data?

If a stop at night bothers nobody, I recreate. If there are already several copies, rolling costs almost nothing, but the way back is as slow as the way there. Blue-green costs a second copy for some time and gives me a return in seconds, so I use it when the way back is what I fear. Canary answers another question: not "does it work?", but "how do real people react?". It needs enough traffic, a number decided before, and someone who can stop it.

For the checkout of a shop we used a canary with five percent of the orders, because a mistake there costs money each minute, and the tests could not say if people would finish a purchase.

The last three put two versions on the same database. If the new one removes a column, none of them helps, and the change must be divided first.

**Rubric**

- Decides by the stop, the doubt and the data, not by fashion
- Gives the cost and the way back of each strategy
- Says what a canary needs: traffic, a number and someone who decides
- Remembers that two versions share the same data

**Lessons:** [Deployment Strategies](../../../modules/m07/deployment-strategies/README.md), [Checks After Deployment](../../../modules/m07/checks-after-deployment/README.md)

## Question 22

**Should a person approve every deployment to production?**

It depends on what that person can see at that moment. An approval is useful when someone knows something that the pipeline does not: that a customer has an event today, that support must be warned, that the migration needs a window.

If the person only looks at green checks and presses the button, the approval adds waiting and no information. I saw a team with two mandatory approvals that took an average of thirty seconds.

So I ask what we fear, and look for a check that answers it. Fear of a useless service: one real operation after the deployment. Fear of not being able to return: a rollback that we practice. When those exist and the changes are small, I accept automatic deployments.

I keep the person for what is hard to undo, such as data, prices or contracts, and where a rule of the sector demands two people. Then I make it worth something: who started it does not approve it, and the request shows the version, the changes and the way back.

**Rubric**

- Asks what the person knows that the pipeline does not
- Describes an empty approval and its cost
- Replaces some approvals with checks and a practiced rollback
- Keeps a person where the change is hard to undo or a rule asks for it

**Lessons:** [Environments and Approval](../../../modules/m07/environments-and-approval/README.md), [Checks After Deployment](../../../modules/m07/checks-after-deployment/README.md), [Urgent Fixes](../../../modules/m07/urgent-fixes/README.md)

## Question 23

**Twenty repositories have copies of the same pipeline, and each one is a little different. How do you bring them together?**

First I find out why they are different. I compare the twenty files and put each difference in one of two groups: an accident, such as an old version of an action, or a real need, such as a database.

Then I extract the smallest part that must be equal, usually the check of the image and the publication, as a reusable workflow in its own repository. The tests stay in each project, because that is where they really differ. I keep few inputs.

I try it in two repositories, one simple and one strange, for some weeks. Only then I offer it to the others, with a pull request ready.

An error in the shared file stops twenty teams on the same morning. So each repository calls it by a full commit SHA, and receives the new version by a pull request that its own checks test.

It also needs an owner, a changelog and a place to ask for help.

If the repositories belong to teams that share nothing, a good template can be enough.

**Rubric**

- Classifies the differences before writing a shared file
- Shares a small part with few inputs, and tries it first
- Controls the risk of one error for everyone, with fixed versions
- Names an owner and support, or says when a template is enough

**Lessons:** [Reusable Workflows](../../../modules/m08/reusable-workflows/README.md), [Keeping a Pipeline Alive](../../../modules/m08/keeping-a-pipeline-alive/README.md), [Pinning Actions](../../../modules/m04/pinning-actions/README.md)

## Question 24

**How can someone who downloads your package know that it came from your pipeline, and what does that not guarantee?**

I would build it in layers, because each one answers a different question.

A checksum beside the file finds a damaged download. It does not say who made the file: whoever can replace the package can replace the checksum on the same page.

An attestation goes further. The job signs, with its temporary identity, a sentence that says which repository, workflow and commit produced a file with this content. The person verifies it with one command, and must say which repository is expected.

None of them says that the program is good. An attestation of a commit with an error is true, and the package is still wrong. For example, if someone with write access puts bad code on `main` without a review, the pipeline signs it with pleasure.

How far I go depends on who receives it. For an internal tool, a checksum and a registry with access control may be enough. For a public library, I would sign and explain in the README how to verify, because a proof that nobody checks protects nobody.

**Rubric**

- Says what a checksum proves and why it does not prove the origin
- Explains an attestation and the need to name the expected repository
- Separates origin from quality, with an example
- Adapts the effort to who receives the package, and thinks of who verifies

**Lessons:** [Provenance Attestations](../../../modules/m05/provenance-attestations/README.md), [Sharing Artifacts Between Jobs](../../../modules/m05/sharing-artifacts/README.md)

---

[Guide](../../../README.md) · [Back to the statements](../../../interviews/questions/README.md)
