# Deployment Strategies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare recreate, rolling, blue-green and canary by cost, risk and way back

## Prerequisites

[Database Changes](../database-changes/README.md), and the image `stockline:local` of the first lesson.

## Concepts

Between the old version and the new one there is a moment. A strategy decides what happens in it: does the service stop, do two versions live together, and how many people meet an error first?

| Strategy | What happens | Cost | Who meets an error | Way back |
|---|---|---|---|---|
| Recreate | Stop the old one, start the new one | None extra, but a stop | Everybody | Recreate again, with another stop |
| Rolling | Replaces the copies one by one | Several copies and something that divides the requests | More people at each copy | Replace them one by one again, slowly |
| Blue-green | Starts a second complete copy, then changes the address | Double for some time | Everybody, but after you checked it | Change the address back, in seconds |
| Canary | Gives the new version to a few people first | Division of requests and good measurements | A few | Send those few back |

`docker compose up` with another image is a recreation: the old container stops before the new one is ready. For Stockline that is some seconds. In the last three strategies two versions work at the same time, usually on the same data, so the rules of the previous lesson are not optional there.

## Examples

A small blue-green on your machine. Compose gives each project its own container, so two projects can run beside each other. First make a second version: write `0.2.1` in `app/__init__.py`, build, and undo it:

```bash
docker build --tag stockline:next .
git restore app
```

Now start blue with the current version, and green beside it with the next one. In Bash, a value before a command is valid only for that command:

```bash
STOCKLINE_IMAGE=stockline:local STOCKLINE_PORT=8091 docker compose --project-name stockline-blue up --detach --wait
STOCKLINE_IMAGE=stockline:next STOCKLINE_PORT=8092 docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

In PowerShell, give the two variables their values before each command:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"; $env:STOCKLINE_PORT = "8091"
docker compose --project-name stockline-blue up --detach --wait
$env:STOCKLINE_IMAGE = "stockline:next"; $env:STOCKLINE_PORT = "8092"
docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

## Expected results

On a Linux machine, both answered at the same time, 0.2.0 on 8091 and 0.2.1 on 8092, and the check accepted green while people could still use blue:

```text
ok  healthy
ok  version 0.2.1
ok  one movement in and one out
The deployment works.
```

What is missing here is the switch. In a real system, a program in front receives every request and sends it to blue or to green. Here you only choose the port. So this shows the two copies and the check, and not the change of address.

## Common errors

Choosing canary without looking at any number: a few people suffer, and nobody notices. Turning blue off in the same minute as the switch: the fast way back was the reason to pay for it. Choosing the most famous strategy for a tool that ten people use in office hours: a stop at night is cheaper and has fewer parts that can fail.

## Safety

The copy that waits is also a door. Green must not be open to the public before the check, and an old blue that stays for weeks keeps its old vulnerabilities. Give it an end date. In a canary, do not choose the first people by a personal characteristic; choose by chance, or ask for volunteers.

## Guided activity

Part one. With the two copies running, record 10 bolts on port 8091. Then predict what `/stock` answers on 8092, and look. What would your users say one minute after the switch? Where must the data be so that this does not happen?

Clean, with the variable `STOCKLINE_IMAGE` still defined in some way, because Compose reads the file again. In Bash:

```bash
export STOCKLINE_IMAGE=stockline:local
docker compose --project-name stockline-blue down --volumes
docker compose --project-name stockline-green down --volumes
```

Part two. Choose a strategy for each case and give the reason, the cost and the way back:

1. An internal report, on one server, used from 9 to 18.
2. A shop with six copies of the program, open day and night, with small changes every day.
3. A new calculation of prices, for a million users. The tests pass, but nobody knows how people will react.
4. A version that removes a column that the previous one reads.

Compare with the [answer](../answers/README.md#deployment-strategies).

## Summary

Recreate stops and is simple, rolling replaces copies little by little, blue-green pays double for a fast return, and canary lets few people meet the error. When two versions share data, the database decides what is possible.

## Navigation

[Guide](../../../README.md) · [Previous: Database Changes](../database-changes/README.md) · [Next: Urgent Fixes](../urgent-fixes/README.md)
