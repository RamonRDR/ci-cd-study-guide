# Expressões e condições

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever condições que executam um step só quando devem e prever o resultado delas

## Pré-requisitos

[Variáveis e contextos](../variables-and-contexts/README.pt-BR.md).

## Conceitos

Algumas etapas não devem rodar sempre: um recado para pull requests, um anúncio só para a `main`. A chave `if` recebe uma expressão, e a etapa ou o job só roda quando o resultado é verdadeiro. Uma etapa que não roda é marcada como pulada, e isso não é uma falha.

Uma expressão compara com `==` e `!=` e junta com `&&` (e), `||` (ou) e `!` (não). Textos usam aspas simples. Em `if`, as marcas `${{ }}` são opcionais, exceto quando a expressão começa com `!`, que tem outro significado em YAML.

Três regras explicam a maioria das surpresas:

- Um texto só é falso quando está vazio. Valores de `env`, de `vars` e de outputs são sempre texto, então `'false'` é verdadeiro.
- Um texto comparado com um booleano antes vira número. `'false'` não é um número, então é diferente de `false` e também de `true`.
- Dois textos são comparados sem olhar maiúsculas e minúsculas.

Então compare texto com texto: `vars.SHOW_VERSION == 'true'`. A [referência de expressões](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions), lida em dezembro de 2026, também lista funções como `contains` e `startsWith`.

## Exemplos

O valor é `"false"`, e seis etapas perguntam sobre ele de jeitos diferentes:

```yaml
name: Conditions
on: [push, pull_request]

permissions:
  contents: read

env:
  PUBLISH: "false"

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: A
        if: env.PUBLISH
        run: echo "A runs"
      - name: B
        if: env.PUBLISH == 'true'
        run: echo "B runs"
      - name: C
        if: env.PUBLISH == false
        run: echo "C runs"
      - name: D
        if: env.PUBLISH == 'FALSE'
        run: echo "D runs"
      - name: E
        if: vars.NOT_CREATED == ''
        run: echo "E runs"
      - name: F
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        run: echo "F runs"
```

## Resultados esperados

Com o act e um push na `main`, quatro etapas rodaram:

```text
A runs
D runs
E runs
F runs
```

A etapa A é a armadilha: o valor diz "false", e a etapa roda. Só a B faz a pergunta certa. A etapa C parece correta e não roda nem com "false" nem com "true".

## Erros comuns

Deixar texto fora das marcas, como em `if: ${{ env.PUBLISH }} == 'true'`: o resultado é um texto comprido, que nunca é vazio, então a etapa sempre roda. Comparar `github.ref` com `main`: o valor é `refs/heads/main`, e o nome curto fica em `github.ref_name`. Usar aspas duplas dentro de uma expressão: é um erro.

## Segurança

Uma condição errada não deixa a execução vermelha. Ela publica quando não deveria, ou pula uma verificação em que todos confiam. Quando uma condição protege algo importante, teste os dois lados: um caso que deve rodar e um que não deve.

## Atividade guiada

Em `practice/m02/expressions-and-conditions/start/checks.yml`, três etapas têm uma condição com erro. A equipe quer isto: mostrar a versão só quando a variável `SHOW_VERSION` do repositório é `true`; saudar só pull requests; anunciar só um push na `main`. Antes de usar o verificador, escreva para cada etapa: com um push na `main` e a variável `SHOW_VERSION` com o texto `false`, ela roda?

```bash
python practice/check.py m02/expressions-and-conditions
```

```text
Checking practice/m02/expressions-and-conditions/start/checks.yml
problem: jobs.test.steps.3.if: expected vars.SHOW_VERSION == 'true', found vars.SHOW_VERSION
problem: jobs.test.steps.4.if: expected github.event_name == 'pull_request', found ${{ github.event_name }} == 'pull_request'
problem: jobs.test.steps.5.if: expected github.event_name == 'push' && github.ref == 'refs/heads/main', found github.event_name == 'push' && github.ref == 'main'
Result: 3 problem(s).
```

O verificador conta as posições a partir de 0, então `steps.3` é a quarta etapa. Neste exercício, ele só aceita o texto exato que pede. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#expressões-e-condições).

## Resumo

`if` decide se uma etapa ou um job roda. Valores de fora são texto, qualquer texto que não é vazio é verdadeiro, e a comparação inteira precisa estar dentro da mesma expressão. Teste também o caso que não deve rodar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Variáveis e contextos](../variables-and-contexts/README.pt-BR.md) · [Próxima: Outputs de steps e jobs](../step-and-job-outputs/README.pt-BR.md)
