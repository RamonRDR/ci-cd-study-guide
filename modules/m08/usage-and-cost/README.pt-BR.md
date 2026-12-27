# Uso e custo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Estimar o que um pipeline consome e cortar desperdício antes de cortar verificações

## Pré-requisitos

[Workflows reutilizáveis](../reusable-workflows/README.pt-BR.md) e as medições de [Um pipeline mais rápido](../../m03/a-faster-pipeline/README.pt-BR.md).

## Conceitos

Em dezembro de 2026, as máquinas padrão do GitHub são gratuitas para repositórios públicos, então seu repositório de prática não custa nada. Em um privado, quem é dono do repositório paga por tempo e armazenamento. Estes são os [preços](https://docs.github.com/en/billing/reference/actions-runner-pricing) daquele mês, em dólares. Eles mudam, então leia a página antes de decidir:

| Máquina | Um minuto |
|---|---|
| Linux, 2 núcleos | US$ 0,006 |
| Windows, 2 núcleos | US$ 0,010 |
| macOS, 3 ou 4 núcleos | US$ 0,062 |

O plano gratuito [inclui](https://docs.github.com/en/billing/concepts/product-billing/github-actions) US$ 12 por mês, o valor de 2.000 minutos de Linux, e 500 MB para artefatos e pacotes. Sem forma de pagamento, os jobs param quando isso acaba. Textos mais antigos falam de "multiplicadores" para Windows e macOS; agora os preços diferentes fazem esse papel.

O tempo é contado por job, e cada um é arredondado para cima, para um minuto inteiro. Então a estimativa é uma multiplicação: execuções por mês, vezes os minutos arredondados dos jobs, vezes o preço. Mesmo quando é gratuito, o mesmo número diz quanto as pessoas esperam.

Corte nesta ordem, porque os primeiros itens não tiram nenhuma verificação:

1. Execuções que repetem outra: o mesmo commit por `push` e por `pull_request`, um agendamento sem mudanças.
2. Execuções que ninguém vai ler: commits antigos de um pull request, com `concurrency`.
3. Arquivos que ninguém vai baixar: `retention-days`.
4. Trabalho feito duas vezes: cache, e jobs muito pequenos que poderiam ser um.
5. Só então, combinações de uma matriz. Passe-as para uma execução semanal antes de apagá-las.

## Exemplos

Estime o `tests.yml` como se o repositório fosse privado. Ele tem quatro jobs em Linux, e supomos que cada um leva menos de um minuto:

```python
import math

LINUX = 0.006
seconds = [25, 20, 40, 5]  # lint, test, postgres, result: invented times
minutes = sum(math.ceil(value / 60) for value in seconds)
print(minutes, "minutes per run,", sum(seconds), "seconds of work")
print("300 runs per month: $%.2f" % (300 * minutes * LINUX))
```

Para usar seus números, abra uma execução e olhe o tempo de cada job. Em um repositório privado, ["Usage"](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time), na mesma página, mostra os minutos que contam.

## Resultados esperados

O programa, executado em uma máquina Linux, diz:

```text
4 minutes per run, 90 seconds of work
300 runs per month: $7.20
```

Quatro minutos para 90 segundos: a diferença é o arredondamento. O job `result` leva 5 segundos e custa o mesmo que o `postgres`. Ainda vale a pena, porque é ele que protege a `main`. É esse tipo de decisão que um número ajuda a tomar.

## Erros comuns

Tirar o Windows da matriz antes de olhar o agendamento: você perde uma verificação e mantém o maior desperdício. Adicionar um filtro de `paths` a um workflow com check obrigatório: ele nunca dá resultado, como você viu em [Checks obrigatórios](../../m03/required-checks/README.pt-BR.md). Esquecer as novas tentativas: cada uma conta de novo.

## Segurança

Um aumento repentino do uso também é sinal de ataque: alguém pode estar usando seus runners para o próprio trabalho. Mantenha os limites de tempo e a aprovação de forks. Se adicionar uma forma de pagamento, crie um orçamento que interrompa o uso, não só um que mande e-mail.

## Atividade guiada

`practice/m08/usage-and-cost/start/compatibility.yml` testa o Stockline em seis combinações. Nenhum ruleset o exige. Suponha um repositório privado e um mês de 30 dias com:

- 100 commits enviados para branches com pull request aberto e 20 merges na `main`;
- 40 segundos para cada job em Linux e 80 para cada job em Windows;
- um pacote de 2 MB em cada job.

```bash
python practice/check.py m08/usage-and-cost
```

```text
Checking practice/m08/usage-and-cost/start/compatibility.yml
problem: on.push.branches: expected ["main"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 0 * * * *
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found (nothing)
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found (nothing)
problem: jobs.test.steps.4.with.retention-days: expected 7, found 90
Result: 5 problem(s).
```

1. Sem o verificador, conte as execuções do mês por origem: branches, `main` e agendamento.
2. Quanto custa uma execução, e o mês? Qual origem é a maior?
3. Conserte o arquivo sem tirar nenhuma combinação e calcule de novo. Os pacotes cabem em 500 MB?

Compare com a [resposta](../answers/README.pt-BR.md#uso-e-custo).

## Resumo

Conte as execuções, arredonde cada job para cima, multiplique pelo preço da máquina. Depois tire o que é repetido ou não lido, e só no fim discuta uma verificação. Os preços têm data; o método não.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Workflows reutilizáveis](../reusable-workflows/README.pt-BR.md) · [Próxima: Manter um pipeline em dia](../keeping-a-pipeline-alive/README.pt-BR.md)
