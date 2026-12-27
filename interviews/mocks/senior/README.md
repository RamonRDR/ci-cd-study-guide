# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Difficulty:** advanced · 60 minutes

Use a clock and answer aloud. Do not open the answers before the end. Give one point for each line of the rubric that you covered.

## Context

You apply for a senior position in a company whose main product is a stock API. Twelve people change it, it runs on three copies and it uses one PostgreSQL. The pipeline grew without a plan, and you would be responsible for its direction. The interviewer cares less about keys of YAML and more about risks, order and reasons. The company is fictional; the deployment log was produced on a test machine.

## Stage 1: From pull request to production

**16 minutes**

Design the path of a change of this API, from the pull request to production. You can start from zero. Tell me which questions you ask first, what each stage proves, where a person decides, and what you leave out in the first month.

## Stage 2: A deployment that went wrong

**14 minutes**

One customer has a smaller installation, with one container and SQLite, that uses the same images. Version 0.3.0 passed staging. In production, the check gives the first part of the log. The person on duty then runs the previous image, 0.2.0, which worked this morning, and receives the second part. The last lines are from the program. In today's deployment, `compose.yaml` also received the line `user: "10002"`; the image normally uses the user 10001. Explain what you see and lead the next thirty minutes.

```text
ok  healthy
ok  version 0.3.0
deployment refused: Remote end closed connection without response

ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response

    quantity = self.stock.move(sku, change)
sqlite3.OperationalError: attempt to write a readonly database
```

## Stage 3: A mandatory column

**10 minutes**

Every movement must now say to which warehouse it belongs. The table has 40 million rows, the three copies are replaced one at a time, and old rows belong to the only warehouse that existed until today. Give me the plan, and say until which point you can go back.

## Stage 4: Opening the door to contributors

**10 minutes**

The repository becomes public next month, and strangers will send pull requests from forks. Today the tests use a key of the warehouse system. Someone proposes `pull_request_target` "so that the key works in forks". What do you decide, and what else do you review before the opening?

## Stage 5: Nobody believes red any more

**10 minutes**

Four of every ten runs on `main` are red, and most of them become green when someone presses the button again. People stopped reading the logs. A manager asks you to remove the required check, because it delays everybody. What do you do in the first week, and in the first quarter?

---

[Guide](../../../README.md) · [Answers](../../../interviews/mocks/senior/answers/README.md)
