# Execuções manuais e agendadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar um workflow à mão com entradas validadas e agendar outro conhecendo os limites do agendamento

## Pré-requisitos

[Usar actions](../using-actions/README.pt-BR.md).

## Conceitos

Nem toda execução responde a um commit. Às vezes uma pessoa quer iniciar uma agora, ou uma verificação precisa se repetir toda semana mesmo que ninguém mude o código. Dois eventos fazem isso, e os dois precisam do arquivo de workflow na branch padrão, normalmente a `main`.

`workflow_dispatch` coloca o botão "Run workflow" na aba Actions. Ele pode pedir entradas. Com `type: choice`, a pessoa escolhe em uma lista em vez de escrever um texto livre, então um valor errado nem é oferecido. Use `type: string` só para texto de verdade e passe esse texto a um comando por `env`, nunca direto dentro de `run`.

`schedule` usa cinco campos: minuto, hora, dia do mês, mês e dia da semana (0 é domingo). Ele tem [limites](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) que surpreendem:

- O horário é UTC, a menos que você acrescente a chave `timezone` abaixo de `cron`.
- Ele não é pontual. Em horários cheios, principalmente no começo de uma hora, uma execução pode atrasar ou não acontecer. Escolha um minuto como 17 ou 43.
- O menor intervalo é de 5 minutos.
- Ele sempre usa o último commit da branch padrão.
- Em um repositório público, ele é desligado depois de 60 dias sem atividade.

## Exemplos

Salve este arquivo como `.github/workflows/daily.yml` no seu repositório de prática e envie para a `main`:

```yaml
name: Daily tests
on:
  workflow_dispatch:
    inputs:
      detail:
        description: How much to show
        type: choice
        options: [short, full]
        default: short
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        env:
          DETAIL: ${{ inputs.detail || 'short' }}
        run: |
          echo "Detail: $DETAIL"
          if [ "$DETAIL" = "full" ]; then
            python -m unittest discover -s tests -v
          else
            python -m unittest discover -s tests
          fi
```

Na aba Actions, escolha "Daily tests", depois "Run workflow", e selecione `full`.

## Resultados esperados

O act imitou os dois eventos com este arquivo. Primeiro o manual com `full`, depois o agendado, os dois reduzidos:

```text
Detail: full
test_version_and_usage (test_server.CommandLineTests.test_version_and_usage) ... ok
Ran 9 tests in 1.089s
```

```text
Detail: short
Ran 9 tests in 1.055s
```

Em uma execução agendada ninguém preenche as entradas, e o `default` não é usado. A parte `|| 'short'` dá o valor para esse caso. O botão, o atraso e os 60 dias vêm da documentação; o act não consegue mostrá-los.

## Erros comuns

Procurar o botão enquanto o arquivo está só em uma branch: ele aparece depois que o arquivo chega à `main`. Trocar os dois primeiros campos: `9 43` não é um horário válido, mas `6 17` é, e significa 17:06. Testar um agendamento esperando: acrescente `workflow_dispatch` ao mesmo arquivo e inicie à mão.

## Segurança

Qualquer pessoa com acesso de escrita pode apertar o botão e escolher a branch, então uma entrada não é uma aprovação. E um agendamento roda sem ninguém olhando: dê a ele só as permissões necessárias e não confie nele para um trabalho que precisa acontecer em um horário exato.

## Atividade guiada

O workflow `practice/m01/manual-and-scheduled-runs/start/python-check.yml` testa o Stockline com outra versão do Python. O arquivo é vulnerável de propósito: não copie para um repositório antes de consertar. A equipe quer:

1. À mão, uma escolha entre 3.12, 3.13 e 3.14, e um texto com o motivo.
2. Sozinho, uma vez por semana, na segunda-feira às 03:17 em Brasília (UTC-3), sem `timezone`.
3. Na execução agendada, a versão 3.12 e o motivo `scheduled run`.

Escreva primeiro em que dias e a que horas, em Brasília, o arquivo inicial roda. Depois:

```bash
python practice/check.py m01/manual-and-scheduled-runs
```

```text
Checking practice/m01/manual-and-scheduled-runs/start/python-check.yml
problem: job test, step 3: text from outside inside the command: inputs.reason
problem: missing command: echo "Reason: $REASON"
problem: on.workflow_dispatch.inputs.python.type: expected choice, found string
problem: on.workflow_dispatch.inputs.python.options: expected ["3.12", "3.13", "3.14"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 17 3 * * *
problem: jobs.test.steps.1.with.python-version: expected ${{ inputs.python || '3.12' }}, found ${{ inputs.python }}
problem: jobs.test.steps.2.env.REASON: expected ${{ inputs.reason || 'scheduled run' }}, found (nothing)
Result: 7 problem(s).
```

Conserte. Compare com a [resposta](../answers/README.pt-BR.md#execuções-manuais-e-agendadas).

## Resumo

Uma execução manual pede entradas, e uma lista é mais segura que um texto livre. Um agendamento é em UTC, pode atrasar, usa só a branch padrão e não tem entradas. Coloque os dois eventos em um arquivo para conseguir testar o agendamento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Usar actions](../using-actions/README.pt-BR.md) · [Próxima: Resumos e anotações](../summaries-and-annotations/README.pt-BR.md)
