# Permissões do token

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dar a cada job só as permissões que ele usa e ler o erro de uma que falta

## Pré-requisitos

[O que um pipeline alcança](../what-a-pipeline-can-reach/README.pt-BR.md).

## Conceitos

Cada job recebe uma chave feita só para ele, o `GITHUB_TOKEN`. Ela funciona em um repositório e [expira quando o job termina](https://docs.github.com/en/actions/concepts/security/github_token). Você não cria nem guarda essa chave. O que você decide é o que ela pode fazer, com `permissions`.

Quatro regras explicam [essa chave](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions):

- **Uma lista fecha o resto.** Se você escreve uma permissão, todas as outras que você não escreveu viram `none`.
- **O job substitui o workflow.** Uma lista dentro de um job não se soma à geral. Ela ocupa o lugar dela.
- **`write` inclui `read`.** Você nunca precisa dos dois para o mesmo nome.
- **`permissions: {}` não dá nada.** É o certo para um job que não lê o repositório nem conversa com o GitHub.

## Exemplos

A equipe quer uma issue quando os testes semanais falham. O workflow mantém `contents: read` para todos, e só o job que abre a issue muda isso:

```yaml
  report:
    needs: test
    if: ${{ failure() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    # This list replaces the general one: here, only issues.
    permissions:
      issues: write
    steps:
      - name: Open an issue
        env:
          GH_TOKEN: ${{ github.token }}
          RUN: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
        run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "$RUN"
```

`gh` é a linha de comando do GitHub, já instalada no runner. Um comando não recebe o token sozinho, então a etapa o entrega em `GH_TOKEN`. O [arquivo completo](../../../practice/m04/token-permissions/answer/weekly.yml) tem o job `test`, um agendamento e um botão.

## Resultados esperados

Com um erro plantado em `app/stock.py`, o act executou o `test`, que falhou, e depois o `report`. Sem o erro, o `report` não rodou. O act não tem um token de verdade, então nenhuma issue foi aberta aqui. Quando falta uma permissão, o GitHub responde com o código 403 e este texto:

```text
Resource not accessible by integration
```

"Integration" é o token do job. A mensagem significa que o token [não tem a permissão](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api), e ela não diz qual. A página da operação da API diz, e o cabeçalho `X-Accepted-GitHub-Permissions` da resposta também. No log, abra "Set up job" e compare com a lista "GITHUB_TOKEN Permissions".

## Erros comuns

Responder ao 403 com `write-all`: acrescente a única permissão que falta, no único job que precisa dela. Colocar `issues: write` em um job que também faz checkout e esquecer `contents: read`: em um repositório privado, o checkout para de funcionar. Dar `contents: write` "para ler melhor": ler só precisa de `read`.

## Segurança

Uma action pode ler o token do job mesmo que você não o passe. Então não coloque uma action que você mal conhece no job que escreve. O job `report` não tem action nem código do repositório, só um comando.

## Atividade guiada

Parte um. A lista geral de um workflow é `contents: read`. Para cada job, diga o que o token dele pode fazer:

1. Não tem `permissions`.
2. Tem `permissions` com `packages: write`.
3. Tem `permissions: {}`.

Parte dois. O arquivo `practice/m04/token-permissions/start/weekly.yml` dá muitas permissões e, mesmo assim, não consegue abrir a issue. Na pasta do guia:

```bash
python practice/check.py m04/token-permissions
```

```text
Checking practice/m04/token-permissions/start/weekly.yml
problem: permission not needed: contents: write
problem: permission not needed: packages: write
problem: permissions: expected {"contents": "read"}, found {"contents": "write", "issues": "write", "packages": "write"}
problem: jobs.report.permissions: expected {"issues": "write"}, found {"contents": "read"}
Result: 4 problem(s).
```

Explique por que ele falha e qual job tem poder demais. Depois conserte o arquivo. Compare com a [resposta](../answers/README.pt-BR.md#permissões-do-token).

## Resumo

Comece com `contents: read` no workflow e dê uma permissão de escrita só dentro do job que a usa. A lista de um job substitui a geral. "Resource not accessible by integration" pede uma permissão, não todas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que um pipeline alcança](../what-a-pipeline-can-reach/README.pt-BR.md) · [Próxima: Segredos](../secrets/README.pt-BR.md)
