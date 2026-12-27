# Checks obrigatórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Exigir os checks certos antes de um merge e evitar os que nunca dão resultado

## Pré-requisitos

[Cobertura e relatórios](../coverage-and-reports/README.pt-BR.md), com os jobs `lint`, `test` e `postgres` no `tests.yml`.

## Conceitos

Até agora, um check vermelho é só informação: o botão de merge continua funcionando. Um ruleset muda isso. Ele é uma lista de regras para uma branch, e uma delas exige que alguns checks passem antes de uma mudança entrar. Em dezembro de 2026, os rulesets estão [disponíveis no plano gratuito para repositórios públicos](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

A regra conhece um check só pelo nome: o `name` do job ou, sem ele, a chave, como `test`. Em uma matriz, o nome inclui os valores. O GitHub então compara nomes e resultados, [com estes efeitos](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks):

| Situação | O check obrigatório | Merge |
|---|---|---|
| O job falhou | Falha | Bloqueado |
| Um filtro de `paths` ou `branches` impediu o workflow | Nunca dá resultado, fica pendente | Bloqueado, sem fim |
| O job mudou de nome | O nome antigo nunca dá resultado | Bloqueado, sem fim |
| Um `if` pulou o job | Conta como sucesso | Permitido |
| Um job em `needs` falhou, e este foi pulado | Pulado, pode não bloquear | Pode ser permitido |

As duas últimas linhas são as perigosas: nada rodou, e a porta está aberta.

## Exemplos

Em vez de exigir três nomes, adicione um job que espera os outros e os julga. Assim o ruleset tem um nome só, que nunca muda:

```yaml
  result:
    needs: [lint, test, postgres]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Every job must have passed
        env:
          RESULTS: ${{ join(needs.*.result, ' ') }}
        run: test "$RESULTS" = "success success success"
```

`always()` faz com que ele rode mesmo depois de uma falha, e a comparação só aceita três sucessos. Faça o push em uma branch e espere uma execução, porque o GitHub só aceita checks que terminaram nos últimos sete dias. Depois [crie o ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. Em Settings, abra Rulesets, escolha "New ruleset" e depois "New branch ruleset".
2. Dê um nome, mantenha Active, deixe a lista de bypass vazia e adicione a branch padrão como alvo.
3. Selecione a regra que exige um pull request, com zero aprovações, porque o GitHub não deixa você aprovar a própria mudança.
4. Selecione a regra que exige status checks, adicione `result` e crie o ruleset.

## Resultados esperados

O workflow foi executado com o act depois de plantar um erro em `app/stock.py`. O job `result` rodou e falhou. Sem `always()`, ele nem rodou:

```text
[Tests/lint    ] Job succeeded
[Tests/test    ] Job failed
[Tests/postgres] Job failed
[Tests/result  ] Failure - Main Every job must have passed
[Tests/result  ] Job failed
```

O act não imita um ruleset. Os passos e a tabela vêm da documentação, lida em dezembro de 2026. Depois de criar o ruleset, um push direto na `main` é recusado, e as mudanças entram por pull request. Para voltar atrás, mude o ruleset para Disabled.

## Erros comuns

Renomear um job e descobrir que todo pull request espera para sempre: mude o ruleset e o nome juntos. Exigir um check que chama um serviço externo instável: um dia ruim desse serviço para a equipe inteira. Adicionar um job e esquecer dele no `needs` de `result`: ninguém o exige.

## Segurança

Um pull request também pode mudar o workflow, e a versão mudada é a que roda. Um check obrigatório não substitui a leitura do diff de `.github/workflows`. Uma pessoa na lista de bypass pode ignorar tudo isso, então mantenha essa lista curta.

## Atividade guiada

O ruleset exige `result`, e o workflow é `practice/m03/required-checks/start/tests.yml`. Na pasta do guia:

```bash
python practice/check.py m03/required-checks
```

```text
Checking practice/m03/required-checks/start/tests.yml
problem: on.pull_request.paths: expected (nothing), found ["app/**", "tests/**"]
problem: jobs.result.needs: expected ["lint", "test", "postgres"], found ["lint", "test"]
problem: jobs.result.if: expected ${{ always() }}, found (nothing)
problem: jobs.result.steps.0.run: expected test "$RESULTS" = "success success success", found test "$RESULTS" = "success success"
Result: 4 problem(s).
```

Com o arquivo inicial, preveja se cada pull request pode receber o merge, e por quê:

1. Ele muda só o `README.md`.
2. Ele quebra um teste da pasta `tests`.
3. Ele quebra só os testes do PostgreSQL.

Conserte o arquivo e preveja de novo. Compare com a [resposta](../answers/README.pt-BR.md#checks-obrigatórios).

## Resumo

Exija um job que sempre roda, espera os outros e só aceita sucesso. Nunca coloque um filtro no workflow de um check obrigatório, e trate o nome dele como parte do contrato.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cobertura e relatórios](../coverage-and-reports/README.pt-BR.md) · [Próxima: Um pipeline mais rápido](../a-faster-pipeline/README.pt-BR.md)
