# Ler uma execução com falha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar o primeiro erro das consequências e apontar a evidência da causa

## Pré-requisitos

[Correções urgentes](../../m07/urgent-fixes/README.pt-BR.md) e o caminho de um check vermelho até a correção, de [De um check com falha à correção](../../m00/a-failing-check/README.pt-BR.md).

## Conceitos

Com um job, a etapa vermelha costuma ser o lugar do erro. Com vários jobs, um erro pode deixar muita coisa vermelha. A maior parte são consequências: falharam porque algo antes falhou. Se você conserta uma consequência, a causa continua lá.

Leia da visão mais ampla para a menor:

1. **A execução:** quais jobs falharam, e quais deles esperam outro com `needs`? Deixe esses para o fim.
2. **As anotações:** são uma lista curta, mas só do que as ferramentas anunciaram.
3. **A etapa:** ache o primeiro erro dela e leia até a mensagem exata.
4. **"Set up job":** a primeira etapa de cada job, escrita pelo GitHub. Ela mostra a imagem e as permissões. Compare com a última execução verde quando ninguém mudou o código.

No fim, escreva uma frase: "a causa é X, e a evidência é a linha Y". Sem a linha, ainda é um palpite.

## Exemplos

Alguém mudou uma palavra em `app/server.py`:

```text
- from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movement
+ from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movment
```

Para ler os logs de uma execução sem o navegador, o `gh` acha o número da execução e mostra só as etapas que falharam. Coloque o número no lugar de `RUN-ID`:

```bash
gh run list --workflow tests.yml --limit 5
gh run view RUN-ID --log-failed
```

## Resultados esperados

O workflow `tests.yml` foi executado com act e essa mudança. Os quatro jobs ficaram vermelhos. Estas são as linhas que importam em cada um:

```text
[Tests/lint    ]   | F401 [*] `app.stock.check_movment` imported but unused
[Tests/lint    ]   | help: Remove unused import: `app.stock.check_movment`
[Tests/lint    ]   | F821 Undefined name `check_movement`
[Tests/lint    ]   |   --> app/server.py:45:27
[Tests/test    ]   | ImportError: Failed to import test module: test_server
[Tests/test    ]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/test    ]   | Ran 7 tests in 0.051s
[Tests/postgres]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/result  ]   ❌  Failure - Main Every job must have passed
```

Uma causa, quatro jobs vermelhos. O `result` só conta os outros. O `lint` aponta para a linha 45, que está certa, e a ajuda dele sugere remover o import, o que pioraria tudo. A linha que explica tudo é "cannot import name 'check_movment'": ela tem a palavra errada e o lugar onde ela não existe. Repare também em "Ran 7 tests": não são 9, porque um arquivo inteiro não carregou.

## Erros comuns

Consertar cada job vermelho como um problema separado: procure primeiro uma palavra que aparece em vários logs. Abrir o último job vermelho porque está no fim da lista: aqui, é o que menos sabe. Pesquisar na página antes de abrir as etapas: a busca do GitHub [só cobre as etapas abertas](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs).

## Segurança

Quando o log não basta, repita a execução com o [log de depuração](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging): a opção aparece quando você executa de novo, ou use `gh run rerun RUN-ID --debug`. Ele escreve muito mais detalhes, e em um repositório público qualquer pessoa com login pode lê-los. Use em uma execução, não sempre.

## Atividade guiada

Um job inicia a API do Stockline e pergunta a versão. O job tem `STOCKLINE_DB: data/stock.db` e `STOCKLINE_PORT: "8097"` em `env`, e estas são as etapas depois do checkout e do Python:

```yaml
      - name: Start the API
        run: python -m app.server > server.txt 2>&1 &
      - name: Ask for the version
        run: curl -sS -f --retry 3 --retry-delay 1 --retry-connrefused --output version.json "http://127.0.0.1:$STOCKLINE_PORT/version"
      - name: Write the summary
        if: ${{ !cancelled() }}
        run: cat version.json >> "$GITHUB_STEP_SUMMARY"
```

Este é o log de uma execução com act, resumido:

```text
[Start/api]   ✅  Success - Main Start the API
[Start/api]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Start/api]   ❌  Failure - Main Ask for the version
[Start/api]   | cat: version.json: No such file or directory
[Start/api]   ❌  Failure - Main Write the summary
[Start/api] 🏁  Job failed
```

1. Coloque os dois erros em ordem e diga qual é consequência do outro.
2. A causa está em uma das etapas vermelhas? Por que "Start the API" está verde?
3. Qual evidência falta no log, e qual etapa a mostraria?
4. Descubra a causa na sua máquina, na pasta `stockline` do guia, sem o workflow.

Compare com a [resposta](../answers/README.pt-BR.md#ler-uma-execução-com-falha).

## Resumo

Deixe para o fim os jobs que esperam outros, procure o primeiro erro com uma mensagem exata e aponte a linha que prova a causa. Se nenhuma linha prova, a próxima mudança é uma etapa que mostre mais.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Funciona localmente, falha no CI](../works-locally-fails-in-ci/README.pt-BR.md)
