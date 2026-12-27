# Variáveis e contextos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher o escopo certo para um valor e diferenciar variável do shell e contexto do workflow

## Pré-requisitos

[Revisar um workflow](../../m01/reviewing-a-workflow/README.pt-BR.md). Também ajuda saber o que é uma variável de ambiente; o guia de Terminal tem [uma aula sobre isso](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.pt-BR.md).

## Conceitos

Um valor repetido em cinco etapas um dia vai estar errado em uma delas. `env` dá um nome a ele, em três níveis: o workflow inteiro, um job ou uma etapa. Se o mesmo nome existe em mais de um nível, vale o mais próximo da etapa.

Há dois jeitos de ler um valor, e eles acontecem em momentos diferentes:

| Você escreve | Quem substitui | Onde funciona |
|---|---|---|
| `$NAME` no Bash, `$env:NAME` no PowerShell | O shell, enquanto o comando roda | Só dentro de `run` |
| `${{ env.NAME }}` | O GitHub Actions, antes de o shell começar | Em muitas chaves, como `if`, `with` e `env` de uma etapa |

O `env` da última linha é um contexto: um grupo de valores que o GitHub Actions conhece. Outros são `github` (evento, branch, commit), `runner` (a máquina) e `vars`. Os valores de `vars` são criados na página do repositório, em Settings, Secrets and variables, Actions, aba Variables. Eles mudam sem um commit. Um que não foi criado é um texto vazio, não um erro.

Nem toda chave pode ler todo contexto. Por exemplo, o `if` de um job é decidido antes de existir uma máquina, então ele não lê `env`; ele lê `github`, `needs`, `vars` e `inputs`. A [tabela oficial](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability), lida em dezembro de 2026, mostra cada chave.

## Exemplos

Este workflow só imprime valores. Leia e procure o nível de cada um:

```yaml
name: Variables
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: shared.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
    steps:
      - name: First
        env:
          STOCKLINE_DB: step.db
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "1: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Second
        run: |
          echo "2: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Third
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
        run: |
          echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
          echo "3: port=$STOCKLINE_PORT warehouse=$WAREHOUSE"
      - name: Fourth
        run: |
          echo "4: port=$STOCKLINE_PORT"
```

## Resultados esperados

Esta é a saída com o act, um programa que imita o GitHub Actions em containers na própria máquina. A variável `WAREHOUSE` não existia:

```text
1: db=step.db port=8091 branch=main
2: db=shared.db port=8091 branch=
3: port=8091 warehouse=north
4: port=8092
```

Na linha 2, o valor da etapa sumiu junto com ela, e `BRANCH` virou um texto vazio sem nenhum aviso. Na linha 3, `||` deu um valor padrão à variável que faltava. Escrever no arquivo `GITHUB_ENV` muda o valor só para as próximas etapas, por isso a linha 3 ainda mostra 8091.

## Erros comuns

Escrever `$STOCKLINE_PORT` em uma etapa com PowerShell: o resultado é vazio, porque o PowerShell precisa de `$env:STOCKLINE_PORT`. Escrever `$NAME` em `if` ou em `with`: nenhum shell lê essas chaves, então use um contexto. Definir um valor em uma etapa e ler em outra: mova para o job. Colocar tudo no topo do arquivo: depois ninguém sabe qual job usa o quê.

## Segurança

`env` e `vars` não são secretos: quem pode ler o arquivo ou o log vê os valores. Senhas têm outro lugar, ensinado em um módulo mais adiante. Repare também que o exemplo passa o nome da branch por `env` e nunca escreve `${{ }}` dentro de `run`: um texto que outras pessoas escolhem poderia virar um comando.

## Atividade guiada

Parte um. Escreva as três linhas que este workflow imprime depois de um push na `main`. Um nome tem um erro de digitação; o que acontece com ele?

```yaml
name: Predict
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: main.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8090"
    steps:
      - name: One
        env:
          STOCKLINE_PORT: "9000"
        run: |
          STOCKLINE_DB=test.db
          echo "1: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Two
        run: |
          echo "STOCKLINE_DB=late.db" >> "$GITHUB_ENV"
          echo "2: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Three
        env:
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "3: $STOCKLINE_DB $STOCKLINE_PORT $BRNCH"
```

Parte dois. Diga onde cada valor deve ficar e por quê:

1. O nome de um banco de dados temporário que uma única etapa usa.
2. O nome do depósito mostrado em um relatório. A equipe muda esse nome todo mês e não quer um commit para isso.
3. Uma chave de liga e desliga que o `if` de um job precisa ler.

Compare com a [resposta](../answers/README.pt-BR.md#variáveis-e-contextos).

## Resumo

Coloque cada valor no menor nível que atende todos os que o leem. Dentro de `run`, o shell lê variáveis; nas outras chaves, o GitHub Actions lê contextos. Um nome errado dá um texto vazio, não um erro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Expressões e condições](../expressions-and-conditions/README.pt-BR.md)
