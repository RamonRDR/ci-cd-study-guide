# The Stockline Project

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run Stockline and its tests on your own machine, with the commands that the pipeline will repeat

## Prerequisites

[Integration, Delivery and Deployment](../integration-delivery-deployment/README.md), [Python 3.12](https://www.python.org/downloads/) or later and [Git](https://git-scm.com/downloads).

## Concepts

Stockline is a small fictional API that records what enters and leaves a stock. It never lets a quantity go below zero. It has no libraries to install, and stays small on purpose: in this guide, what grows is the pipeline around it.

A pipeline only repeats commands. So the first step is always to know the commands and see them work on your machine. If a command needs a secret click or a file that only you have, the pipeline cannot repeat it.

Each command ends with an exit code. Zero means success, and any other number means failure. This number is what a pipeline reads to decide between green and red. It does not read the text.

## Examples

Get the guide and enter the project folder. If `python` does not exist on your Linux or macOS machine, use `python3`:

```bash
git clone https://github.com/RamonRDR/ci-cd-study-guide.git
cd ci-cd-study-guide/stockline
python -m unittest discover -s tests
python -m app.server --version
python -m app.server
```

The last command keeps the API running. In another terminal, record a delivery and read the stock. In Bash:

```bash
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
curl http://127.0.0.1:8090/stock
```

In PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
Invoke-RestMethod http://127.0.0.1:8090/stock
```

Go back to the first terminal and press Ctrl+C to stop the API.

## Expected results

The tests and the version, on a Linux machine. The time changes at each run:

```text
Ran 9 tests in 1.076s

OK
stockline 0.1.0
```

The two answers of the API, as `curl` shows them. PowerShell shows the same data as a table:

```text
{"sku": "BOLT-M8", "quantity": 10}
{"BOLT-M8": 10}
```

## Common errors

"No module named app": you are not in the `stockline` folder. "Address already in use" or a similar message: another copy is still running, or another program uses port 8090. Stop it, or choose another port with the variable `STOCKLINE_PORT`. Old quantities after a restart: the data stays in the file `stockline.db`.

## Safety

Stockline has no login, so it listens only on `127.0.0.1`, which other machines cannot reach. Do not change that address, and use only invented data.

## Guided activity

See the exit code with your own eyes. Before you run each pair, write the number that you expect. In Bash, the code of the last command is `$?`:

```bash
python -m unittest discover -s tests
echo $?
python -m unittest discover -s test
echo $?
```

In PowerShell, use `$LASTEXITCODE` instead of `echo $?`. Then answer:

1. What is different in the second command, and what does its message say?
2. What would a pipeline show for each one?
3. Which of the commands of this lesson does not fit a pipeline as it is, and why?

Compare with the [answer](../answers/README.md#the-stockline-project).

## Summary

Know the commands before you automate them. For Stockline, they are one line for the tests and one for the version. The pipeline will run the same lines and look only at the exit code.

## Navigation

[Guide](../../../README.md) · [Previous: Integration, Delivery and Deployment](../integration-delivery-deployment/README.md) · [Next: Your Practice Repository](../practice-repository/README.md)
