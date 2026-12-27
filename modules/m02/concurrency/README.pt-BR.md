# Concorrência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cancelar execuções substituídas de um pull request sem interromper um deploy

## Pré-requisitos

[Timeouts e falhas](../timeouts-and-failures/README.pt-BR.md).

## Conceitos

Você envia três commits para um pull request em cinco minutos. Três execuções começam, e só a última importa. Ao mesmo tempo, dois deploys que rodam juntos podem deixar o servidor com metade de cada versão. A chave `concurrency` resolve os dois casos: ela dá nome a um grupo, e só uma execução ou um job do grupo roda por vez.

O que acontece com os outros depende de duas chaves. Estas são as regras da [página oficial](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency), lida em dezembro de 2026:

| Você escreve | O que está rodando | Os que esperam |
|---|---|---|
| Só `group` | Continua | Só o mais novo espera; o anterior é cancelado |
| `cancel-in-progress: true` | É cancelado | O mais novo começa |
| `queue: max` | Continua | Até 100 esperam em uma fila |

`queue` [chegou em maio de 2026](https://github.blog/changelog/2026-05-07-github-actions-concurrency-groups-now-allow-larger-queues) e não pode ser usada junto com `cancel-in-progress: true`. O actionlint 1.7.12 ainda não conhece a chave e a aponta como erro.

O nome do grupo decide quem disputa com quem. Ele vale para o repositório inteiro, então dois workflows com o mesmo nome de grupo atrapalham um ao outro. Comece com `github.workflow`.

## Exemplos

Para um workflow que só executa testes em pull requests, coloque este fragmento no nível de `on` e `jobs`:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

`github.ref` é diferente em cada pull request, então um commit novo cancela só a execução anterior do mesmo. Quando o mesmo workflow também roda na `main`, cancelar deixa de ser bom: cada commit da `main` merece o próprio resultado. Uma expressão separa os dois casos:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

Leia `A && B || C` como "se A, então B, senão C". `github.run_id` é único, então cada execução na `main` fica sozinha no próprio grupo. Um deploy tem o próprio fragmento, dentro do job:

```yaml
concurrency:
  group: stockline-production
  cancel-in-progress: false
```

## Resultados esperados

No GitHub, você deve ver a execução mais antiga do pull request como cancelada, e um segundo deploy como pendente enquanto o primeiro roda. Esta aula não foi executada: o act não imita grupos. As regras vêm da documentação, e os fragmentos foram conferidos com o actionlint dentro de workflows completos.

## Erros comuns

Um nome fixo para tudo: pull requests de pessoas diferentes cancelam uns aos outros. Usar `github.run_id` no grupo de um deploy: cada execução tem o próprio grupo, então nada espera. Esperar que todo deploy aconteça: sem `queue: max`, um mais novo substitui o que estava esperando. Contar com a ordem exata da fila: o GitHub não a garante.

## Segurança

Cancele só o que pode ser repetido sem dano, como testes. Um deploy, uma migração de banco de dados ou uma publicação que para no meio pode deixar um estado que ninguém planejou. Repare que uma regra no nível do workflow também cancela o job de deploy que está dentro dele.

## Atividade guiada

`practice/m02/concurrency/start/delivery.yml` testa pull requests e a `main` e tem um job que faz o papel do deploy. O grupo dele é o texto fixo `stockline`, com `cancel-in-progress: true`. Preveja o que acontece em cada caso:

1. O pull request 7 está sendo testado, e alguém envia um commit para o pull request 8.
2. O deploy da `main` está na metade, e alguém abre um pull request.

```bash
python practice/check.py m02/concurrency
```

```text
Checking practice/m02/concurrency/start/delivery.yml
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found stockline
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found true
problem: jobs.deploy.concurrency.group: expected stockline-production, found (nothing)
problem: jobs.deploy.concurrency.cancel-in-progress: expected false, found (nothing)
Result: 4 problem(s).
```

Conserte o arquivo. Depois preveja de novo, com o arquivo consertado: três commits chegam à `main` com um minuto de intervalo, e cada deploy leva dez minutos. Quantos deploys rodam? Compare com a [resposta](../answers/README.pt-BR.md#concorrência).

## Resumo

O grupo diz quem disputa, e `cancel-in-progress` diz se o que está rodando é encerrado. Cancele testes antigos do mesmo pull request, preserve cada execução da `main` e faça os deploys esperarem em um grupo só deles.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Timeouts e falhas](../timeouts-and-failures/README.pt-BR.md) · [Próxima: Funções de status e limpeza](../status-functions-and-cleanup/README.pt-BR.md)
