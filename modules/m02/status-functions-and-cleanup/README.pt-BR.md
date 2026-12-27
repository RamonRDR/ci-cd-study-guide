# Funções de status e limpeza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Guardar evidências e limpar depois de uma falha sem esconder a falha

## Pré-requisitos

[Concorrência](../concurrency/README.pt-BR.md).

## Conceitos

Quando uma etapa falha, as próximas não rodam. Isso é certo para um deploy e ruim para dois tipos de etapa: a que guarda a evidência e a que faz a limpeza. Elas são mais úteis exatamente quando algo quebrou.

O motivo é uma regra escondida. Um `if` sem função de status, ou nenhum `if`, inclui `success()`. Para mudar isso, escreva a função que você quer:

| Função | Roda após sucesso | Roda após falha | Roda após cancelamento |
|---|---|---|---|
| `success()`, o padrão | Sim | Não | Não |
| `failure()` | Não | Sim | Não |
| `${{ !cancelled() }}` | Sim | Sim | Não |
| `always()` | Sim | Sim | Sim |

Prefira `!cancelled()` para relatórios e evidências, como o GitHub [recomenda](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions). Deixe `always()` para uma limpeza curta que precisa acontecer mesmo assim. Depois de um cancelamento, o que ainda estiver rodando é encerrado à força [após 5 minutos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation).

A máquina desaparece no fim do job, com todos os arquivos. Para ler um arquivo depois, envie-o como artefato, um arquivo guardado junto com a execução no GitHub.

## Exemplos

A primeira etapa deste workflow falha de propósito, e as outras perguntam sobre ela de jeitos diferentes:

```yaml
name: Status
on: push

permissions:
  contents: read

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Break on purpose
        id: broken
        run: test -f missing.txt
      - name: A
        run: echo "A, no condition"
      - name: B
        if: steps.broken.outcome == 'failure'
        run: echo "B, only the outcome"
      - name: C
        if: failure() && steps.broken.outcome == 'failure'
        run: echo "C, failure() and the outcome"
      - name: D
        if: ${{ !cancelled() }}
        run: echo "D, not cancelled()"
      - name: E
        if: always()
        run: echo "E, always()"
```

Este fragmento é uma etapa que guarda um log com `actions/upload-artifact`. Ele vai na lista `steps`:

```yaml
- name: Keep the log
  if: ${{ !cancelled() }}
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

## Resultados esperados

Com o act, três etapas rodaram depois da falha, e o job terminou como falha mesmo assim:

```text
C, failure() and the outcome
D, not cancelled()
E, always()
```

A etapa B é a surpresa: a pergunta dela tem resposta sim, mas o `success()` escondido diz não. O fragmento do artefato só foi conferido com a documentação da action, porque o act 0.2.99 não aceita o envio desta versão.

## Erros comuns

Usar `continue-on-error` para que a limpeza possa rodar: a limpeza roda, e a falha some. Escrever `if: !cancelled()` sem as marcas: o YAML dá outro significado ao `!`. Enviar um arquivo que nunca foi criado: por padrão a action só avisa; use `if-no-files-found: error` quando o arquivo precisa existir.

## Segurança

Em um repositório público, outras pessoas podem baixar um artefato. Antes de enviar um log, pense no que o programa escreve nele: endereços, nomes, tokens. Envie um arquivo, não a pasta inteira, e use um `retention-days` curto.

## Atividade guiada

`practice/m02/status-functions-and-cleanup/start/smoke.yml` inicia a API do Stockline em segundo plano, grava o log e o número do processo em arquivos e consulta `/health`. As três últimas etapas explicam uma falha, guardam o log e param a API. Suponha que a consulta à API falhe. Quais dessas três etapas rodam? Depois:

```bash
python practice/check.py m02/status-functions-and-cleanup
```

```text
Checking practice/m02/status-functions-and-cleanup/start/smoke.yml
problem: job smoke, step 7: the command ignores its own failure
problem: missing command: kill "$(cat server.pid)"
problem: jobs.smoke.steps.4.if: expected failure() && steps.health.outcome == 'failure', found steps.health.outcome == 'failure'
problem: jobs.smoke.steps.5.if: expected ${{ !cancelled() }}, found (nothing)
problem: jobs.smoke.steps.6.if: expected always() && steps.start.outcome == 'success', found success()
Result: 5 problem(s).
```

Conserte o arquivo e explique por que a última etapa também pergunta por `steps.start.outcome`. Compare com a [resposta](../answers/README.pt-BR.md#funções-de-status-e-limpeza).

## Resumo

Sem uma função de status, uma condição inclui `success()`. Use `failure()` para explicar, `!cancelled()` para guardar evidências e `always()` para uma limpeza curta. O job continua vermelho, e agora diz por quê.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Concorrência](../concurrency/README.pt-BR.md)
