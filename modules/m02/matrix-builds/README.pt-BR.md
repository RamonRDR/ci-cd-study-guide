# Matriz de execuções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar as mesmas verificações em vários sistemas e versões sem repetir o job

## Pré-requisitos

[Dependências entre jobs](../job-dependencies/README.pt-BR.md).

## Conceitos

Um programa pode funcionar no Ubuntu com Python 3.12 e quebrar no Windows ou na próxima versão. Copiar o job para cada caso funciona até alguém mudar uma cópia e esquecer as outras. Uma matriz é uma lista de valores com a qual o GitHub cria um job para cada combinação.

| Chave em `strategy` | O que faz |
|---|---|
| `matrix` | Lista os valores; dois sistemas e três versões dão seis jobs |
| `exclude`, dentro de `matrix` | Tira combinações |
| `include`, dentro de `matrix` | Acrescenta uma combinação, ou um valor às que existem |
| `fail-fast` | Quando um job falha, cancela os outros. Vem ligado por padrão |

Cada job lê os próprios valores no contexto `matrix`, por exemplo `${{ matrix.os }}`. A lista sozinha não muda nada: o job precisa usar cada valor em algum lugar.

`fail-fast` economiza tempo, mas esconde informação: com uma falha no Windows, você não descobre se o Ubuntu também falha. Para testes, `fail-fast: false` costuma dar um diagnóstico melhor. Em dezembro de 2026, o [limite](https://docs.github.com/en/actions/reference/limits) é de 256 jobs por matriz em uma execução. Sua paciência acaba bem antes.

## Exemplos

Esta matriz começa com quatro combinações, perde uma e ganha outra. O job só imprime os valores:

```yaml
name: Matrix
on: push

permissions:
  contents: read

jobs:
  test:
    runs-on: ${{ matrix.os }}
    timeout-minutes: 5
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.12", "3.13"]
        exclude:
          - os: windows-latest
            python: "3.13"
        include:
          - os: ubuntu-latest
            python: "3.14"
    steps:
      - name: Show the combination
        shell: bash
        env:
          OS: ${{ matrix.os }}
          PYTHON: ${{ matrix.python }}
        run: echo "os=$OS python=$PYTHON"
```

Em um job real, `matrix.python` vai para `python-version` de `actions/setup-python`, e os testes vêm em seguida.

## Resultados esperados

O act criou quatro jobs. Aqui eles estão em ordem, porque rodam ao mesmo tempo e o log os mistura:

```text
os=ubuntu-latest python=3.12
os=ubuntu-latest python=3.13
os=windows-latest python=3.12
os=ubuntu-latest python=3.14
```

Para este teste, os dois rótulos apontavam para o mesmo container Linux. Isso prova a lista de combinações, não que algo funciona no Windows.

## Erros comuns

Escrever uma versão sem aspas: o YAML lê `3.10` como o número 3.1. Declarar `os` e deixar `runs-on: ubuntu-latest`: todos os jobs rodam no Ubuntu. Esperar um output para cada combinação: todas escrevem no mesmo nome, e a última vale. Testar todas as combinações de tudo: escolha as que seus usuários têm.

## Segurança

Uma matriz multiplica tudo o que está no job, inclusive os erros. Uma etapa que publica um pacote rodaria uma vez por combinação. Deixe a publicação em um job separado, com `needs` apontando para a matriz; ele espera todas as combinações.

## Atividade guiada

`practice/m02/matrix-builds/start/matrix.yml` deveria testar o Stockline no Ubuntu e no Windows com Python 3.12 e 3.13, e no Ubuntu também com 3.14. Uma falha não deve cancelar os outros jobs. Alguém escreveu, viu tudo verde e encerrou a tarefa. Leia o arquivo e responda antes de usar o verificador:

1. Quantos jobs ele cria?
2. Quantas combinações diferentes ele testa de verdade?

```bash
python practice/check.py m02/matrix-builds
```

```text
Checking practice/m02/matrix-builds/start/matrix.yml
problem: jobs.test.runs-on: expected ${{ matrix.os }}, found ubuntu-latest
problem: jobs.test.strategy.fail-fast: expected false, found (nothing)
problem: jobs.test.strategy.matrix.include.0.os: expected ubuntu-latest, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected ${{ matrix.python }}, found 3.12
Result: 4 problem(s).
```

Conserte o arquivo. Depois explique o que aconteceria se você corrigisse `runs-on` e esquecesse o `include`. Compare com a [resposta](../answers/README.pt-BR.md#matriz-de-execuções).

## Resumo

Uma matriz cria um job por combinação, `exclude` tira e `include` acrescenta. Os valores só importam onde o job os usa. Escolha `fail-fast: false` quando quiser ver todas as falhas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dependências entre jobs](../job-dependencies/README.pt-BR.md) · [Próxima: Timeouts e falhas](../timeouts-and-failures/README.pt-BR.md)
