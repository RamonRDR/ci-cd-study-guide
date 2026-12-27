# Steps and Shells

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write steps that stop at the first error on Ubuntu and on Windows

## Prerequisites

[Jobs and Runners](../jobs-and-runners/README.md). On Windows, you also need Git Bash, which comes with Git.

## Concepts

Each `run` is a small script given to a new shell. The step becomes red only if that shell ends with a code other than zero. So the important question is: when a line in the middle fails, does the shell stop? It [depends on the shell](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell):

| Shell | Where | A line fails in the middle | A failure before a pipe |
|---|---|---|---|
| Nothing written (`bash -e`) | Default on Ubuntu | Stops, red | Lost, continues |
| `shell: bash` | Ubuntu and Windows | Stops, red | Stops, red |
| `pwsh` | Default on Windows | A program such as `python`: continues | Continues |

The first two rows look equal and are not. When you write `shell: bash`, GitHub also turns on `pipefail`: a chain of commands joined by `|` fails if any of them fails. Without it, only the last command of the chain counts.

In PowerShell, an error of PowerShell itself stops the step. A program that ends with a code other than zero does not, and the step takes the code of the last program. Two ways to solve it: one program in each step, or `shell: bash`.

## Examples

You can see the difference on your machine. The folder `test` does not exist, so the first command fails. Run each line in Bash, in the folder `stockline`:

```bash
bash -e -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
bash -e -o pipefail -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
```

And this is a step for Windows, written without a shell:

```yaml
# Bad example: on Windows, the failure of the first line is lost.
      - name: Tests and version
        run: |
          python -m unittest discover -s test
          python -m app.server --version
```

## Expected results

The two Bash lines, on a Linux machine, with the long error message shortened:

```text
ImportError: Start directory is not importable: 'test'
next line
0
ImportError: Start directory is not importable: 'test'
1
```

The first one would be green. For the Windows step, the same two commands ran in PowerShell 7 on Linux, with the lines that GitHub adds to the script:

```text
ImportError: Start directory is not importable: 'test'
stockline 0.1.0
code 0
```

No test ran, the version appeared, and the step would be green.

## Common errors

Setting a variable in one step and reading it in the next: each `run` is a new shell. Changing the folder with `cd` and expecting the next step to be there: use `working-directory`. Believing that `shell: bash` only repeats the default of Ubuntu: it also adds `pipefail`.

## Safety

Never paste into `run` a text that another person controls, such as the title of a pull request: the shell would read it as a command. A later module shows the safe way, through a variable.

## Guided activity

The file `practice/m01/steps-and-shells/start/shells.yml` has one job on Ubuntu and one on Windows. Suppose that a test of Stockline fails. Before you run anything, write the color of each job. Then ask the checker:

```bash
python practice/check.py m01/steps-and-shells
```

```text
Checking practice/m01/steps-and-shells/start/shells.yml
problem: defaults.run.shell: expected bash, found (nothing)
problem: jobs.windows.steps.2.shell: expected (nothing), found cmd
Result: 2 problem(s).
```

The first line asks for this block at the level of the workflow, which chooses the shell of every `run`:

```yaml
defaults:
  run:
    shell: bash
```

Positions in the messages start at 0, so `steps.2` is the third step. Repair the file, and explain why the block alone does not solve the Windows job. Compare with the [answer](../answers/README.md#steps-and-shells).

## Summary

A green step means that its shell ended with zero, not that every line worked. `shell: bash` stops at the first error and inside pipes, on both systems. In PowerShell, give each program its own step.

## Navigation

[Guide](../../../README.md) · [Previous: Jobs and Runners](../jobs-and-runners/README.md) · [Next: Using Actions](../using-actions/README.md)
