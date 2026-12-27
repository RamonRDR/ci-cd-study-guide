# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Difficulty:** intermediate · 45 minutes

Use a clock and answer aloud. Do not open the answers before the end. Give one point for each line of the rubric that you covered.

## Context

You apply for a mid-level backend position. The team has six people and publishes a Python API every week from a tag. You would share the care of the pipeline with one more person. The interviewer brings real problems of a normal month and wants to see the order in which you work. The company, the times and the changes are invented; the test failure below was produced with a real program.

## Stage 1: Red, and nobody changed the code

**10 minutes**

A scheduled run on `main` was green on December 24 and is red on December 27. It is the same commit, the same Python and the same packages. This is the log, shortened. How do you find the cause in general, and what do you see here?

```text
F.........
FAIL: test_a_new_order_is_on_time (test_orders.OrderTests.test_a_new_order_is_on_time)
    self.assertEqual(status("2026-12-24"), "on time")
AssertionError: 'late' != 'on time'
Ran 10 tests in 1.102s
FAILED (failures=1)
```

## Stage 2: Review of a diff

**12 minutes**

The release failed last week when someone ran it a second time, and this pull request "makes it robust". Lines with `-` leave and lines with `+` enter. In the current file, `TAG` comes from `github.ref_name` by `env`, and `smoke` runs the package that was built. All the checks are green. Review it.

```text
 permissions:
-  contents: read
+  contents: write
 jobs:
   release:
-    needs: smoke
+    needs: package
     runs-on: ubuntu-latest
     timeout-minutes: 5
-    permissions:
-      contents: write
     steps:
       (download of the package, not changed)
       - name: Create the release
-        run: gh release create "$TAG" --verify-tag --draft --notes-file dist/notes.md dist/stockline.pyz
+        run: gh release create "${{ github.ref_name }}" --generate-notes dist/stockline.pyz || true
```

## Stage 3: Twenty-five minutes

**8 minutes**

People complain that a pull request takes 25 minutes. This is the plan of the jobs, with the usual times. Where do you look first, and which times do you expect after your change?

```text
lint       1 min    no needs
test      11 min    needs lint        (4 min install, 7 min tests)
postgres   5 min    needs test
image      8 min    needs postgres
```

## Stage 4: A secret in a log

**9 minutes**

A message arrives: the password of the warehouse system is readable in the log of yesterday's run. The repository is public. The step wrote it in base64 "to debug", so GitHub did not hide it. You are the only person available. What do you do, minute by minute, and what do you change afterwards?

## Stage 5: A check that people dislike

**6 minutes**

The tests on Windows failed twice this month because of the runner, not the code. Half of the team wants to delete them. Two customers run the program on Windows. How do you take this conversation to a decision?

---

[Guide](../../../README.md) · [Answers](../../../interviews/mocks/mid/answers/README.md)
