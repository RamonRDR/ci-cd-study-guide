# Senior Mock Interview: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Stage 1: From pull request to production

Before drawing, I ask three things: how often do we want to deliver, how long can the service be bad, and who answers at night? I will assume several deliveries per week, some minutes, and a small group on call. Another answer would change the design.

In the pull request, I want a fast answer: style, unit tests and the tests with a real PostgreSQL, in parallel, and one required job that joins them and refuses a result that is not success. These jobs only read, and they receive no secrets, because they run code that nobody approved yet.

After the merge, the pipeline builds the image once, starts it, tests it and only then publishes it. Its digest is the name that travels. Only the job that publishes can write packages.

Staging receives that digest, with its own configuration. The check asks from outside: is it healthy, is it this version, does one movement go in and out? Then a person approves production. The approval belongs to the environment, which accepts only `main`, and deployments wait for each other in one group. In production, the copies are replaced one at a time, with the same check, and the page records digest, version and commit.

The way back exists from the first day: the same workflow door, with the previous digest, and I would rehearse it every month. Database changes go in steps that the previous version accepts, or this way back is false.

In the first month I leave out canary, several regions and automatic rollback. They need measurements that we do not have yet. I would first measure the time from merge to production and how many deployments need a correction. If those numbers are good for some time, removing the human approval is a fair conversation. If I could keep only two pieces, I would keep one image for every place and a rehearsed way back.

**Rubric**

- Asks about frequency, risk and people before drawing
- Builds once and carries the same digest to production
- Separates permissions: proposed code never runs with secrets or write access
- Says what each stage proves, and includes a check after the deployment and a rehearsed way back
- Leaves something out on purpose and says when it would change

## Stage 2: A deployment that went wrong

First, the effect: the service reads and does not write. Health is green because it only reads, so any monitor that looks at health says that all is well, while every delivery is refused. I would tell people now that movements are not being recorded, and ask who can note them on paper.

Second, the diagnosis. The previous image fails in the same way, and it worked this morning. So the image is not the cause; what stayed is. The program says `attempt to write a readonly database`. The new line runs it as the user 10002, and the file of the database belongs to 10001. The other user can read it and cannot write. All the evidence agrees.

Third, the action. A deployment has an image and a configuration, and we returned only half. I go back to both, 0.2.0 and the `compose.yaml` of this morning, by the usual path, and I run the same check. I do not open the permissions of the file to everybody and I do not copy a new line by hand at this hour: both create a state that nobody recorded. When the three lines are `ok` and the movement works, I tell people that it is over, and then the movements on paper enter.

After that, two questions. Why did staging pass? Probably its volume was new and belonged to the new user, so it never had old data. I would confirm that, and test each deployment on a volume that a previous version created. And why did the way back fail? Because our rollback receives only a digest. I would record the commit of the configuration together with the digest, and return both.

0.3.0 itself may be good. It goes again tomorrow, without the change of user. That change comes alone, with a step that gives the files to the new owner and a written way back.

**Rubric**

- Says who is affected first, and that health is green while writing fails
- Concludes from the second part that the image is not the cause
- Connects the user, the owner of the file and the message of the program
- Returns image and configuration by the usual path, and proves it with the same check
- Corrects the process: old data in staging, and configuration recorded with the digest

## Stage 3: A mandatory column

The rule that guides me: at each step, the version that is running and the previous one must both work, because during the replacement they live together.

Step one, I add the column and let it be empty. The current version does not know it, so I first confirm that its insertions name their columns. I also give the command a short limit of waiting for the lock, so that it gives up and does not stop everybody.

Step two, a version that always writes the warehouse and treats an empty value as the old one. From here, new rows are complete. I can still return to the previous version; it would leave some rows empty, and the reading already accepts them.

Step three, when no old copy is running, I fill the old rows in small batches, for example by ranges of the identifier, with a pause between them. It is a job that I can stop and repeat, and it runs outside the deployment, because it can take hours. I count the empty rows until the number is zero and stays there.

Step four, the rule in the database: the column becomes mandatory. In PostgreSQL I would add the rule without checking the old rows, and validate it later, so the table is not closed for a long time. I would rehearse it on a copy with the same size and measure.

That is my limit. After step four, the version that does not write the column can no longer insert, so I wait some weeks of normal work before it. To go back then, I first remove the rule, which is quick.

The alternative is a fixed default value in the column. It is simpler, and with one warehouse it is even correct. I would not keep it, because a client that forgets the field would silently record in the wrong place. And clients of the API need a date too: the field starts optional, with a notice.

**Rubric**

- Starts from the rule that two versions live together at each step
- Orders it well: optional column, version that writes it, fill, mandatory
- Fills the old rows in batches that can stop and repeat, outside the deployment
- Says exactly after which step the way back closes, and waits before it
- Compares with a simpler alternative, or thinks of the clients of the API

## Stage 4: Opening the door to contributors

I say no to the proposal, and I explain it with one sentence: the key would be in the same job as code that a stranger wrote. That event runs with the trust of our repository. To test the change we would have to download it, and then any line of a test can read the key. The empty secret in a fork is the protection, not the problem.

Then I solve the real need. Most tests do not need the true warehouse. I would put a false one, started by the job, with the answers that we care about, and that runs for everybody without a key. The few tests that need the real system run after the merge, on `main`, when a person has read the code. The price is that some problems appear a little later, so that run must have an owner and must stop the delivery when it is red.

Before the opening, I review in order of damage. First the history: if a password was ever in a commit or a log, it changes before the repository is public, because cleaning the history does not call back the copies. Then the access: read by default in every workflow, write only in the jobs that publish, and those only from `main`. The deployment keys go to an environment that accepts only `main` and asks for an approval. Runs of new contributors wait for approval, and whoever approves reads the changes in the workflow files and in the tests first. I check that no text of a pull request, such as the title or the name of the branch, enters a script. And if some job uses our own machines, it does not serve this repository.

At the end I write a short page for contributors that says what runs and why some checks appear only after the merge. I would revisit it after the first ten contributions.

**Rubric**

- Refuses the proposal and names the mix: trusted event, foreign code and a key
- Solves the need with a false service, and real tests after the merge
- Admits the cost: some problems are found later
- Changes every password that was ever in the history or in a log
- Reviews permissions, environments, approval of runs and text from outside

## Stage 5: Nobody believes red any more

The manager is right about the cost, so I start there and not with a principle. Today the check delays people and does not protect them, because everybody learned to press the button until it is green. Removing it takes away the delay and leaves a team without any signal. I ask for two weeks and give numbers in return.

In the first week I classify. I take the last fifty red runs and write the first error of each one. I expect few causes for most of them: three or four tests, one download, one service. This list is worth more than any opinion.

Then I separate the unstable tests from the others. They go to a job that still runs and is not required, each one with an owner and a date. If the date passes, the test is repaired or deleted, and we decide that openly. The required check keeps only what we believe in, so from that day red means something again. I do not add automatic retries around the whole suite. They would hide the same problem, and also a real error that appears only sometimes.

I do say what we lose: while a test is in that list, its rule is not protected. For a rule about money or stock, I would repair it first and not move it.

For the quarter, I propose two numbers on the wall of the team: how many red runs were not caused by the change, and how long people wait. One person per week looks at the red runs of `main`, by turns, with time reserved for it. If `main` is red for a real reason, repairing it comes before new work, or we revert.

I would show the manager the numbers after two weeks. If the false failures did not fall clearly, I was wrong about the causes, and I would come back with another plan, including the option of removing the check. I would not ask people to trust it. Trust returns when red is right several times in a row.

**Rubric**

- Accepts that the complaint is fair, and asks for a short time with numbers in return
- Classifies real failures before choosing a repair
- Takes unstable tests out of the required check, with an owner and a date, and says what is lost
- Does not hide the problem with automatic repetition
- Defines how to know if the plan failed

**Lessons:** [Promoting the Same Artifact](../../../../modules/m06/promoting-the-same-artifact/README.md), [Checks After Deployment](../../../../modules/m07/checks-after-deployment/README.md), [Rolling Back](../../../../modules/m07/rolling-back/README.md), [Database Changes](../../../../modules/m07/database-changes/README.md), [Pull Requests from Forks](../../../../modules/m04/pull-requests-from-forks/README.md), [Reruns and Flaky Checks](../../../../modules/m08/reruns-and-flaky-checks/README.md), [Environments and Approval](../../../../modules/m07/environments-and-approval/README.md)

---

[Guide](../../../../README.md) · [Back to the statements](../../../../interviews/mocks/senior/README.md)
