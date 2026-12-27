# Expressões e funções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Como comparar valores e as funções que decidem se uma etapa ou um job roda.

## ${{ }}

Marca uma expressão. O GitHub Actions a troca pelo valor antes de o shell começar.

**Sintaxe**

```text
${{ EXPRESSION }}
```

**Exemplo**

```yaml
- name: Show the branch
  env:
    BRANCH: ${{ github.ref_name }}
  run: echo "$BRANCH"
```

**Cuidado:** Em `if` as marcas são opcionais, exceto quando a expressão começa com `!`. Dentro de `run`, elas escrevem o próprio script, então use `env` para texto de fora.

**Aprenda:** [Variáveis e contextos](../../modules/m02/variables-and-contexts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions)

## ==

Compara dois valores. O oposto é `!=`. Textos ficam entre aspas simples, e letras maiúsculas não fazem diferença.

**Sintaxe**

```text
VALUE == 'TEXT'
VALUE != 'TEXT'
```

**Exemplo**

```yaml
if: vars.SHOW_VERSION == 'true'
```

**Cuidado:** Valores de `env`, `vars` e outputs são texto, então compare com `'true'`, nunca com `true`. Sozinho, o texto `'false'` conta como verdadeiro.

**Aprenda:** [Expressões e condições](../../modules/m02/expressions-and-conditions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## A && B || C

Funciona como "se A, então B, senão C", para escolher entre dois valores em uma linha.

**Sintaxe**

```text
${{ CONDITION && VALUE || OTHER_VALUE }}
```

**Exemplo**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
```

**Cuidado:** Se B é vazio, `false` ou 0, o resultado é C mesmo quando A é verdadeiro.

**Aprenda:** [Concorrência](../../modules/m02/concurrency/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## startsWith()

É verdadeira quando um texto começa com outro, por exemplo para reconhecer uma tag de versão.

**Sintaxe**

```text
startsWith(TEXT, START)
```

**Exemplo**

```yaml
if: startsWith(github.ref, 'refs/tags/v')
```

**Cuidado:** `github.ref` traz o nome completo, então `startsWith(github.ref, 'v')` é sempre falso.

**Aprenda:** [Publicar em um registry](../../modules/m05/publishing-to-a-registry/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#startswith)

## contains()

É verdadeira quando uma lista tem um valor ou quando um texto tem outro dentro dele.

**Sintaxe**

```text
contains(LIST_OR_TEXT, VALUE)
```

**Exemplo**

```yaml
if: ${{ !cancelled() && contains(needs.*.result, 'failure') }}
```

**Cuidado:** Em um texto, aceita qualquer parte: `contains(github.ref, 'main')` também é verdadeira para a branch `maintenance`. Para pedir uma branch, use `==`.

**Aprenda:** [Expressões e condições](../../modules/m02/expressions-and-conditions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#contains)

## join()

Junta os valores de uma lista em um texto, por exemplo os resultados de todos os jobs em `needs`.

**Sintaxe**

```text
join(LIST, 'SEPARATOR')
```

**Exemplo**

```yaml
- name: Every job must have passed
  env:
    RESULTS: ${{ join(needs.*.result, ' ') }}
  run: test "$RESULTS" = "success success success"
```

**Cuidado:** Sem um separador, usa uma vírgula. Quando você adiciona um job a `needs`, o texto esperado também precisa de mais um `success`.

**Aprenda:** [Checks obrigatórios](../../modules/m03/required-checks/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#join)

## failure()

É verdadeira quando uma etapa anterior falhou ou, em um job, quando um job antes dele na cadeia falhou.

**Sintaxe**

```yaml
if: failure()
```

**Exemplo**

```yaml
- name: Show the log of the container
  if: failure()
  run: docker logs stockline
```

**Cuidado:** Um job pulado não é um job que falhou, e uma falha permitida por `continue-on-error` não conta.

**Aprenda:** [Funções de status e limpeza](../../modules/m02/status-functions-and-cleanup/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#failure)

## always()

Executa a etapa ou o job em todos os casos, também depois de uma falha ou de um cancelamento. Reserve para uma limpeza curta.

**Sintaxe**

```yaml
if: always()
```

**Exemplo**

```yaml
- name: Remove the container
  if: always()
  run: docker rm --force --volumes stockline
```

**Cuidado:** Nunca use em um job que publica ou faz deploy: ela ignora o resultado dos testes.

**Aprenda:** [Funções de status e limpeza](../../modules/m02/status-functions-and-cleanup/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#always)

## !cancelled()

Executa a etapa ou o job depois de sucesso ou falha, mas não depois de um cancelamento. É a escolha certa para guardar evidências.

**Sintaxe**

```yaml
if: ${{ !cancelled() }}
```

**Exemplo**

```yaml
- name: Write the report
  if: ${{ !cancelled() }}
  run: coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
```

**Cuidado:** Aqui as marcas `${{ }}` não são opcionais: em YAML, um valor que começa com `!` tem outro significado.

**Aprenda:** [Funções de status e limpeza](../../modules/m02/status-functions-and-cleanup/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Contextos](../contexts/README.pt-BR.md) · [Próxima: Arquivos de ambiente e comandos](../environment-files-and-commands/README.pt-BR.md)
