# Anatomia de um workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Nomear as partes de um arquivo de workflow e prever a ordem em que rodam

## Pré-requisitos

[De um check com falha à correção](../../m00/a-failing-check/README.pt-BR.md), com o workflow `tests.yml` no seu repositório de prática.

## Conceitos

Um arquivo de workflow tem três níveis, e a indentação diz a qual nível uma chave pertence. Quando você sabe o nível, sabe o que a chave pode mudar.

| Nível | Chaves comuns | Pergunta que responde |
|---|---|---|
| Workflow | `name`, `on`, `permissions`, `jobs` | Quando ele roda e em que pode mexer? |
| Job | `runs-on`, `timeout-minutes`, `needs`, `steps` | Em qual máquina, por quanto tempo, depois de qual job? |
| Etapa | `name`, `uses` ou `run`, `with` | O que é feito agora? |

A ordem tem duas regras:

- **Etapas** de um job rodam de cima para baixo, uma por vez. Se uma falha, as seguintes normalmente não rodam.
- **Jobs** rodam [em paralelo por padrão](https://docs.github.com/en/actions/get-started/understand-github-actions). A posição deles no arquivo não significa nada. Um job só espera outro se disser isso com `needs`, que o próximo módulo estuda.

O nome que você dá a um job, como `test`, é o identificador dele. Se o job não tem `name`, é esse identificador que você vê no pull request.

## Exemplos

Este workflow tem dois jobs. Antes de continuar, decida qual termina primeiro:

```yaml
name: Anatomy
on:
  push:
    branches: [main]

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
        run: python -m unittest discover -s tests
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Show the version
        run: python -m app.server --version
```

## Resultados esperados

Estas linhas vêm de uma execução com o [act](https://github.com/nektos/act), um programa que imita o GitHub Actions em contêineres. Elas estão reduzidas, e nada rodou no GitHub:

```text
[Anatomy/version]   | stockline 0.1.0
[Anatomy/version]   Job succeeded
[Anatomy/test   ]   | Ran 9 tests in 1.124s
[Anatomy/test   ]   Job succeeded
```

`version` é o segundo no arquivo e terminou primeiro, porque o comando dele é mais rápido. Outra execução pode dar outra ordem. Cada job repete o checkout, porque cada um tem a própria máquina.

## Erros comuns

Colocar um job "deploy" no fim do arquivo e achar que ele espera: sem `needs`, ele começa junto com os testes. Escrever `timeout-minutes` no nível do workflow: a chave só existe em um job ou em uma etapa, e o GitHub recusa o arquivo. Juntar `uses` e `run` em uma etapa: cada etapa faz só um dos dois.

## Segurança

Procure `permissions` em dois níveis. No nível do workflow, ela vale para todos os jobs, e um job pode ter a própria. Uma revisão que lê só o começo do arquivo pode não ver um job que pede mais.

## Atividade guiada

Leia este workflow. Cada letra é uma linha em um log:

```yaml
name: Order
on: push

permissions:
  contents: read

jobs:
  one:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "A"
      - run: echo "B"
  two:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "C"
  three:
    needs: one
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "D"
```

Para cada frase, responda sempre, às vezes ou nunca:

1. A aparece antes de B.
2. C aparece antes de A.
3. D aparece antes de B.
4. D aparece antes de C.
5. Se a etapa de A falha, C aparece mesmo assim.
6. Se a etapa de A falha, D aparece mesmo assim.

Depois salve como `.github/workflows/order.yml` no seu repositório de prática, faça o push e veja o horário de início de cada job. Compare com a [resposta](../answers/README.pt-BR.md#anatomia-de-um-workflow).

## Resumo

Workflow, job e etapa são três níveis, cada um com as próprias chaves. As etapas seguem a ordem do arquivo. Os jobs começam juntos, exceto quando um deles declara que precisa de outro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Eventos e filtros](../events-and-filters/README.pt-BR.md)
