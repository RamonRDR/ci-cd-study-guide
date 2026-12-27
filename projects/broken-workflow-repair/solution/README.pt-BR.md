# Broken Workflow Repair: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`morning.yml`](../../../practice/m09/broken-workflow-repair/answer/morning.yml)

```yaml
name: Morning check
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      version: ${{ steps.version.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
      - name: Read the version of the code
        id: version
        run: echo "version=$(python -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"

  api:
    needs: tests
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8097"
      STOCKLINE_DB: morning.db
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Start the API
        run: |
          python -m app.server > server.log 2>&1 &
          echo $! > server.pid
      - name: Wait until it answers
        run: curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/health"
      - name: It must have the version of the code
        env:
          VERSION: ${{ needs.tests.outputs.version }}
        run: curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/version" | grep -F "\"$VERSION\""
      - name: Ten bolts enter and four leave
        run: |
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": 10}'
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": -4}'
          test "$(curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/stock")" = '{"BOLT-M8": 6}'
      - name: Show what the API wrote
        if: failure()
        run: cat server.log
      - name: Stop the API
        if: always()
        run: kill "$(cat server.pid)"

  report:
    needs: [tests, api]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    env:
      TESTS: ${{ needs.tests.result }}
      API: ${{ needs.api.result }}
    steps:
      - name: Write the table that the team reads
        run: |
          echo "| Job | Result |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| tests | $TESTS |" >> "$GITHUB_STEP_SUMMARY"
          echo "| api | $API |" >> "$GITHUB_STEP_SUMMARY"
      - name: Both must have passed
        run: test "$TESTS $API" = "success success"
```

## Verificação

```bash
python practice/check.py m09/broken-workflow-repair --answer
```

```text
Checking practice/m09/broken-workflow-repair/answer/morning.yml
Result: no problem found.
```

Com act, os três jobs do arquivo corrigido ficaram verdes. Depois quebramos a mesma regra do estoque do terceiro log. Agora `tests` falha, `api` não inicia, e a tabela chega mesmo assim, de um `report` vermelho:

```text
[Morning check/tests] 🏁  Job failed
| tests | failure |
| api | skipped |
[Morning check/report]   ❌  Failure - Main Both must have passed
```

## Decisões

A ordem em que os defeitos aparecem é mais útil que uma lista de linhas:

| Grupo | Defeito | O que causa |
|---|---|---|
| Para o arquivo | `[main` sem o colchete final | Nada pode ser lido, então nada roda |
| Para o arquivo | `timeout-minutes: 5m` | A chave aceita só um número |
| Para o arquivo | `needs: [test, api]` | O job se chama `tests` |
| Etapa vermelha | `STOCKLINE_PORT: "8090"` em uma etapa | Ela vence o valor do job, então a API escuta em outra porta |
| Etapa vermelha | A versão vai para `GITHUB_ENV` | Ela fica no primeiro job, e o segundo compara com um texto vazio |
| Verde e errado | Os testes dentro de `echo "$( )"` | A etapa termina com o código do `echo`, que é zero |
| Verde e errado | Uma mensagem depois da comparação do estoque | O estoque errado vira só uma linha no log |
| Verde e errado | Um sucesso basta em `report` | Uma metade quebrada é anunciada como boa |
| Momento errado | `report` sem `always()` | Nenhuma tabela nos dias em que ela importa |
| Momento errado | O log da API sem `failure()` | Ele só aparece quando ninguém precisa |
| Momento errado | `failure()` em "Stop the API" | Depois de um sucesso, a API continua viva |

Não reescrevemos o arquivo, embora um mais curto seja possível. Uma correção é revisada contra a versão antiga, e um diff pequeno deixa as quatro pessoas verem qual linha era delas. Um novo desenho é outro pull request, em um dia calmo.

## O que ficou de fora

A tabela não diz por que algo falhou: os logs dizem. A pessoa do balcão ainda precisa abrir a página da execução, porque ninguém envia a tabela para ela. As mesmas verificações poderiam ficar em um job, mas aí a primeira falha esconderia a segunda.

## Extensões

1. O actionlint encontra o grupo que para o arquivo, e no início só o primeiro defeito dele. Os três do grupo "Verde e errado" são linhas válidas, então nem a ferramenta nem a cor os mostra. Só um Stockline quebrado mostra.
2. Por exemplo: toda mudança de workflow chega por pull request, com uma execução verde e uma vermelha que prova que a verificação ainda funciona. Custa alguns minutos por mudança. Teria parado o primeiro grupo na hora, e o terceiro quando alguém tentasse produzir a execução vermelha.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
