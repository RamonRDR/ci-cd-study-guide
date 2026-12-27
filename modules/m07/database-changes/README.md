# Database Changes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Plan a database change in steps that let the previous version keep working

## Prerequisites

[Rolling Back](../rolling-back/README.md), and basic SQL. The FastAPI guide shows [how to write a migration](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.md), if you want to review it.

## Concepts

An image can go back in minutes. A database cannot, because it is only one, and it keeps changing. So the question before a change of table is not "does the new version work with it?", but "does the previous version still work with it?". If the answer is no, you have no rollback.

Suppose that the column `change` of Stockline should be called `units`. One command renames it, and in that second the version that is running stops. Divide the change in three steps, in different deployments:

1. **Expand:** add the new column, which may be empty. The old version does not notice it. The new version writes both columns and still reads the old one.
2. **Migrate:** when no copy of the old version is running, fill the empty places. Then a next version reads the new column, and still writes both.
3. **Contract:** when you are sure that you will not go back, remove the old column.

The order has a simple rule. What adds comes before the new version. What removes comes after the last version that used it.

## Examples

This script plays four versions against the four states of the database. Only 0.2.0 exists; the others are invented. Each one records 5 units over a stock of 10 and reads the total, and `ok` means 15. Save it as `versions.py` in an empty folder and run `python versions.py`. It needs SQLite 3.35 or later, which `python -c "import sqlite3; print(sqlite3.sqlite_version)"` shows:

```python
import sqlite3

# What each version writes for one movement, and what it reads.
BOTH = "INSERT INTO movements (sku, change, units) VALUES ('BOLT-M8', 5, 5)"
VERSIONS = {
    "0.2.0": ("INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 5)", "change"),
    "0.3.0": (BOTH, "change"),
    "0.4.0": (BOTH, "units"),
    "0.5.0": ("INSERT INTO movements (sku, units) VALUES ('BOLT-M8', 5)", "units"),
}
STEPS = [
    ("start", "INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 10)"),
    ("expand", "ALTER TABLE movements ADD COLUMN units INTEGER"),
    ("migrate", "UPDATE movements SET units = change WHERE units IS NULL"),
    ("contract", "ALTER TABLE movements DROP COLUMN change"),
]

data = sqlite3.connect(":memory:", isolation_level=None)
data.execute("CREATE TABLE movements (id INTEGER PRIMARY KEY, sku TEXT NOT NULL, change INTEGER NOT NULL)")
print("database  " + "  ".join(VERSIONS))
for step, command in STEPS:
    data.execute(command)
    results = []
    for write, column in VERSIONS.values():
        data.execute("BEGIN")
        try:
            data.execute(write)
            total = data.execute(f"SELECT SUM({column}) FROM movements").fetchone()[0]
            results.append("ok" if total == 15 else str(total))
        except sqlite3.Error:
            results.append("error")
        data.execute("ROLLBACK")
    print(f"{step:10}" + "  ".join(f"{result:5}" for result in results))
```

## Expected results

These are the first three rows, on a Linux machine. The last one is for you:

```text
database  0.2.0  0.3.0  0.4.0  0.5.0
start     ok     error  error  error
expand    ok     ok     5      error
migrate   ok     ok     ok     error
```

Read a row from left to right to see who can live together. After `expand`, 0.2.0 and 0.3.0 both work, so you can deploy and also go back. The `5` is the dangerous result: 0.4.0 arrived before the old rows were filled, and it gives a wrong total without any error.

## Common errors

Putting the three steps in one release, "because it is only a name": you lose the way back at the first of them. Filling the new column while the old version still writes: its new rows stay empty, so fill again before you continue. Forgetting the contraction: years later nobody knows which column is true. Updating millions of rows in one command: people wait while the table is busy.

## Safety

Before you remove anything, have a backup that someone already restored once. The SQL guide teaches [how to do both](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.md). Remember what a backup costs: restoring it also deletes everything recorded after it. And give the program that runs every day no permission to change tables; only the migration needs it.

## Guided activity

1. Before you run the script, write the row `contract` for the four versions.
2. Production runs 0.4.0 after `migrate`, and it has an error. To which versions can you go back? And after `contract`, with 0.5.0 running?
3. The plan has a hole. Look at the columns 0.4.0 and 0.5.0: there is no row where both work, so the last deployment cannot happen without a stop. Which rule of the old column causes it? Read the `CREATE TABLE` and find it.
4. Write the step that is missing between `migrate` and `contract`.

Compare with the [answer](../answers/README.md#database-changes).

## Summary

Add first, fill in the middle, remove at the end, each in its own deployment. After every step, the previous version must still work. When it does not, you passed the point of no return, so choose that moment on purpose.

## Navigation

[Guide](../../../README.md) · [Previous: Rolling Back](../rolling-back/README.md) · [Next: Deployment Strategies](../deployment-strategies/README.md)
