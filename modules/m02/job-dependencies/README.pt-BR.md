# Dependências entre jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar jobs pelo que precisam e explicar o que acontece depois de um job que falhou ou foi pulado

## Pré-requisitos

[Outputs de steps e jobs](../step-and-job-outputs/README.pt-BR.md).

## Conceitos

Os jobs começam juntos, a não ser que você diga o contrário. Isso é bom para a velocidade e ruim para um pacote montado antes de os testes terminarem. `needs` diz quais jobs precisam terminar primeiro e, por padrão, eles também precisam ter sucesso.

Um job terminado tem um de quatro resultados: `success`, `failure`, `cancelled` ou `skipped`. Um job é pulado quando o próprio `if` dele é falso, ou quando um job de que ele precisa falhou ou foi pulado. O efeito continua pela cadeia, como diz a [referência](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds).

Às vezes um job precisa rodar mesmo assim, por exemplo para contar o que aconteceu. Nesse caso, o `if` dele precisa de uma função de status. `${{ !cancelled() }}` significa "rode com sucesso ou falha, mas não se alguém cancelou". `failure()` significa "rode só se algum job antes de mim falhou". Dentro desse job, `needs.JOB.result` diz o resultado de cada um. A última aula deste módulo volta a essas funções.

## Exemplos

`package` precisa de dois jobs, e `publish` precisa de `package`. As duas chaves permitem quebrar ou pular os testes de propósito quando você inicia o workflow à mão:

```yaml
name: Dependencies
on:
  workflow_dispatch:
    inputs:
      break:
        type: boolean
        default: false
      skip:
        type: boolean
        default: false

permissions:
  contents: read

jobs:
  test:
    if: ${{ !inputs.skip }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Stand-in for the tests
        env:
          BREAK: ${{ inputs.break }}
        run: test "$BREAK" != "true"

  docs:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "docs runs"

  package:
    needs: [test, docs]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "package runs"

  publish:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "publish runs"

  report:
    needs: [test, docs, package]
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - env:
          TEST: ${{ needs.test.result }}
          DOCS: ${{ needs.docs.result }}
          PACKAGE: ${{ needs.package.result }}
        run: echo "test=$TEST docs=$DOCS package=$PACKAGE"
```

## Resultados esperados

Estas são as linhas de `report` em três execuções com o act: normal, com `break` e com `skip`:

```text
test=success docs=success package=success
test=failure docs=success package=skipped
test=skipped docs=success package=skipped
```

Na segunda e na terceira execução, `publish` também não rodou. A segunda execução terminou como falha, embora `report` estivesse verde. A terceira terminou com sucesso, embora nada tenha sido testado nem empacotado.

## Erros comuns

Esperar que arquivos passem por `needs`: ele dá ordem e outputs, e cada job continua com a própria máquina. Escrever `if: needs.test.result == 'failure'` sem uma função de status: a regra padrão também exige sucesso, então o job nunca roda. Ligar cada job ao anterior: uma corrente de que ninguém precisa só faz as pessoas esperarem.

## Segurança

Nunca coloque `always()` ou `!cancelled()` em um job que publica ou faz deploy. A função deles é ignorar o resultado dos jobs anteriores, então uma versão com testes que falharam sairia. Essas funções são para relatórios e limpeza.

## Atividade guiada

Este é o plano de outro workflow, com uma linha por job:

```text
lint:    no needs
test:    no needs
package: needs lint and test, runs if inputs.case != 'package'
smoke:   needs package
notify:  needs package and smoke, runs if failure()
```

Copie a tabela e preencha com success, failure ou skipped. Ainda não execute nada:

| Caso | package | smoke | notify | Execução inteira |
|---|---|---|---|---|
| 1. Tudo passa | ? | ? | ? | ? |
| 2. `lint` falha | ? | ? | ? | ? |
| 3. O `if` de `package` é falso | ? | ? | ? | ? |

Depois responda: no caso 3, alguém recebe um aviso de que não existe pacote? Compare com a [resposta](../answers/README.pt-BR.md#dependências-entre-jobs).

## Resumo

`needs` cria a ordem e barra o que depende de um job que falhou ou foi pulado. Uma função de status em `if` muda isso, só para relatórios. Um job pulado não faz a execução falhar, então uma execução verde pode significar que nada foi feito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Outputs de steps e jobs](../step-and-job-outputs/README.pt-BR.md) · [Próxima: Matriz de execuções](../matrix-builds/README.pt-BR.md)
