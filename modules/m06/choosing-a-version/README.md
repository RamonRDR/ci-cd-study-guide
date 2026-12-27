# Choosing a Version

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose the next version number from the effect of a change on the user

## Prerequisites

[Provenance Attestations](../../m05/provenance-attestations/README.md). The meaning of the three numbers is in the [Git guide](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/07-semantic-versioning/README.md), if you want to review it.

## Concepts

A version number answers one question for the person who uses your program: can I update without changing anything? The size of the diff does not answer it. One changed line can break every client, and a week of cleaning can be invisible.

So first list what people can depend on. This is the public part, or contract. Stockline has two:

- **The API:** the addresses, the fields of each answer, the status codes and the values that are accepted.
- **The command:** its options, the variables that it reads, the text of `--version` and the exit codes.

Then look at the effect of the change on them. [Semantic Versioning](https://semver.org/) allows anything to change while the first number is 0. That helps nobody to decide, so this project adds its own rule for that phase:

| For the user | After 0.2.0 | After 1.4.2 |
|---|---|---|
| Something that worked stops working | 0.3.0 | 2.0.0 |
| Something new is possible, and the rest is equal | 0.3.0 | 1.5.0 |
| A wrong behavior now does what was promised | 0.2.1 | 1.4.3 |

When a release has several changes, the one with the strongest effect decides. A tool can count commits, but it does not know who depends on what. That judgment is yours, and it belongs in the pull request, where someone can disagree.

## Examples

A partner of Stockline has this small client:

```python
import json
import urllib.request

with urllib.request.urlopen("http://127.0.0.1:8090/stock") as answer:
    stock = json.load(answer)
print("BOLT-M8:", stock.get("BOLT-M8", 0))
```

Someone wants to add more data to `/stock` later, and puts the quantities inside a field. In `app/server.py`, only the end of one line changes, from `else quantities)` to `else {"items": quantities})`.

## Expected results

The client was run on a Linux machine with a stock of 10 units, against 0.2.0 and then against the changed copy:

```text
BOLT-M8: 10
BOLT-M8: 0
```

The second answer is wrong, and the exit code is still 0. No error, no warning: the partner may order bolts that already exist. A test of Stockline fails with this change, and that is useful. But whoever updates the test without asking who reads `/stock` hides the only alarm. This is 0.3.0, not 0.2.1.

## Common errors

Choosing by the effort: "it was only one line, so it is a patch". Staying in 0.x for years so as not to promise anything, while other teams already depend on the API: 1.0.0 says that you know that. Calling a change a fix because the old behavior was ugly: if it was promised, changing it breaks someone.

## Safety

A number is a promise, not a protection. When you are the user, a "patch" of a dependency can also break or attack you. Keep the exact versions and hashes of the earlier modules, whatever the number says.

## Guided activity

Each item is the only change of a release. Write the next version after 0.2.0 and after 1.4.2, and who notices the change:

1. A new address, `/movements` with GET, lists the last movements.
2. The largest movement goes from 1,000,000 to 500,000 units.
3. `--version` shows `Stockline v0.2.0` and no longer `stockline 0.2.0`.
4. When the database cannot be read, `/health` answers 503. Before, the connection closed without an answer.
5. A `sku` made only of spaces is refused. The error message always said "1 to 40 printable ASCII characters", and a space is one of them.
6. The function `move`, in `app/stock.py`, is renamed to `record`.

Which item looks like a fix and is not? Compare with the [answer](../answers/README.md#choosing-a-version).

## Summary

List what people can depend on, ask what stops working for them, and let the strongest effect choose the number. The size of the change does not count.

## Navigation

[Guide](../../../README.md) · [Next: One Source for the Version](../one-source-of-version/README.md)
