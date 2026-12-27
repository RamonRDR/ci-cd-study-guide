# Junior Mock Interview: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Stage 1: A pipeline that you know

I will use my practice repository, which has a small stock API. The workflow starts when someone opens or updates a pull request, and again when a change enters `main`. It has separate jobs for the style, the unit tests and the tests with a real PostgreSQL. A last job, `result`, joins the three, and the branch rule requires it.

I chose the pull request as the first event because I want the answer before the merge, not after. Each job starts on a clean machine, so if I forget to commit a file, the pipeline finds it.

Green tells me that the commands ended with code 0. It does not tell me that the program is correct. If nobody wrote a test for a large delivery, the pipeline will not ask that question. I also look at the number of tests that ran, because a filter in the command can leave some out. I practiced this alone, so I have not yet seen it with a large team, and I would like to learn how you do it.

**Rubric**

- Names the event and why it comes before the merge
- Describes the jobs by what they protect, not only by their names
- Explains that green means exit code 0, and gives one thing that it does not prove
- Is honest about the size of the experience

## Stage 2: Walk me through a workflow

I read it from the outside in. It starts only with a push to `main`, the general permission is to read, both jobs have a time limit and the actions are fixed by a full commit. Those last three are good.

Then I follow the package. `tools/package.py` writes in `dist`, but the upload takes `build`. That folder does not exist. By default the action only gives a warning, so `package` would be green and nothing would be kept. This is my first comment: change the path to `dist` and add `if-no-files-found: error`, so that a missing package becomes red.

My second comment is about the order. `smoke` has no `needs`, so both jobs start together, and it looks for an artifact that does not exist yet. It needs `needs: package`. Even with a correct path, it would fail or depend on luck.

Third, this runs after the merge. I would add `pull_request`, so that we know before. And `smoke` uses the Python of the image, while `package` uses 3.12. I would ask if that is on purpose, because the answer decides whether it is a problem.

The first two must change before the merge. For the others I would leave a question or a suggestion. And I would try the build once on my machine before writing, to see the folder with my own eyes.

**Rubric**

- Explains the purpose of the file before looking for errors
- Finds that the upload takes a folder that nobody writes, and that the job stays green
- Finds the missing `needs` and says what happens without it
- Notices that nothing runs before the merge
- Separates what blocks the merge from what is a suggestion

## Stage 3: A red pull request

The first real error is `No module named 'requests'`. The test file could not even be loaded, so this is not a wrong result of a test. The number confirms it: 7 and not 9. The tests of the server were replaced by one loading error, and the others passed.

It works on my laptop because `requests` is installed there, probably from another project. The runner starts empty and has only what the repository asks for. So the pipeline is right, and my change is incomplete.

To prove it, I would create a new virtual environment, without that package, and run the same command. I expect the same message.

Then there are two ways. Stockline has no libraries for its normal use, so I would first ask if one call is worth the first dependency, because `urllib.request` of Python can do it. If the team wants the library, I add it to the short list of requirements, generate the complete list with versions and hashes, and install from that list in the job. What I would not do is put `pip install requests` directly in the workflow, without a version: the pipeline would be green and the next person would have the same problem. After the commit, I check that the new run belongs to it and that the 9 tests ran, plus the new ones.

**Rubric**

- Points to the exact line and says that a file was not loaded
- Uses the number of tests as evidence
- Explains the difference between the laptop and the clean machine, and how to prove it
- Repairs the list of dependencies, with versions, and not only the workflow
- Does not propose to run the job again or to skip the test

## Stage 4: Friday afternoon

First I would find out what is red, because the answer depends on that, and it takes two minutes. I would say: "Give me a moment to read the first error, and I will come back with options."

If a test found an error in my change, joining it puts the error in `main` just before the weekend. I would propose to leave this part out, or to join on Monday. If the check fails for a reason that is not mine, for example a server that does not answer, one new run is fair, and I write down that it happened.

I would explain why I do not want `|| true`. It does not skip this failure only. It makes the command always end well, for everybody, and on Monday nothing will be red to remind us. If the business really cannot wait, there are better ways: join a smaller change, or remove the check from the rule for a defined time, with an issue, an owner and a date, decided by who is responsible for the repository. That leaves a trace.

If the person insists, I do not fight and I do not hide it either. I say that I am not comfortable making that decision alone, I ask the person responsible, and I write the risk in the pull request. Maybe I am missing some context, so I also ask what happens if this waits until Monday.

**Rubric**

- Reads the failure before taking a position
- Explains that `|| true` hides every future failure of that command
- Offers at least one real alternative with a small scope
- Leaves a trace: an issue, an owner and a date
- Disagrees with respect and knows whom to ask

**Lessons:** [Why Automate](../../../../modules/m00/why-automate/README.md), [From a Failing Check to a Fix](../../../../modules/m00/a-failing-check/README.md), [Reviewing a Workflow](../../../../modules/m01/reviewing-a-workflow/README.md), [Job Dependencies](../../../../modules/m02/job-dependencies/README.md), [Installing Dependencies](../../../../modules/m03/installing-dependencies/README.md), [Sharing Artifacts Between Jobs](../../../../modules/m05/sharing-artifacts/README.md)

---

[Guide](../../../../README.md) · [Back to the statements](../../../../interviews/mocks/junior/README.md)
