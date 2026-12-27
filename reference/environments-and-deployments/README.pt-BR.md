# Ambientes e deploys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

O ambiente de um job e as regras que decidem quem e o que chega até ele.

## environment

Liga um job a um ambiente, como `staging`. O job espera as regras do ambiente, e o GitHub registra um deploy.

**Sintaxe**

```yaml
environment: NAME
```

**Exemplo**

```yaml
runs-on: ubuntu-latest
timeout-minutes: 10
environment: staging
```

**Cuidado:** Um nome com erro de digitação não gera erro: o GitHub cria um ambiente novo sem nenhuma proteção. Antes, crie e proteja o ambiente em Settings.

**Aprenda:** [Ambientes e aprovação](../../modules/m07/environments-and-approval/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idenvironment)

## environment.url

Registra um endereço junto com o deploy, para que as pessoas abram a versão que está no ar.

**Sintaxe**

```yaml
environment:
  name: NAME
  url: ADDRESS
```

**Exemplo**

```yaml
environment:
  name: staging
  url: ${{ steps.address.outputs.url }}
```

**Cuidado:** O endereço é só um link e não prova que a versão funciona. Uma etapa do job precisa verificar isso.

**Aprenda:** [Deploy em homologação](../../modules/m07/deploying-to-staging/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-environment-name-and-url)

## Required reviewers

Faz o job esperar até que uma de até seis pessoas ou equipes escolhidas o aprove.

**Sintaxe**

```text
Settings > Environments > NAME > Required reviewers
```

**Exemplo**

```text
Environment: production
Required reviewers: ana
Prevent self-review: on
```

**Cuidado:** Sem "Prevent self-review", um revisor que iniciou a execução pode aprová-la sozinho. Um job que ninguém aprova em 30 dias falha.

**Aprenda:** [Ambientes e aprovação](../../modules/m07/environments-and-approval/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#required-reviewers)

## Wait timer

Segura o job por um número de minutos antes de ele começar, de 1 a 43.200, que são 30 dias.

**Sintaxe**

```text
Settings > Environments > NAME > Wait timer
```

**Exemplo**

```text
Environment: production
Wait timer: 10 minutes
```

**Cuidado:** Ele só dá tempo para as pessoas interromperem um deploy. Quando o tempo acaba, o job segue, mesmo que ninguém tenha olhado.

**Aprenda:** [Ambientes e aprovação](../../modules/m07/environments-and-approval/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#wait-timer)

## Deployment branches and tags

Limita quais branches ou tags podem usar o ambiente, com um padrão para cada tipo.

**Sintaxe**

```text
Settings > Environments > NAME > Deployment branches and tags
```

**Exemplo**

```text
Environment: production
Selected branches and tags
  Tag: v*
```

**Cuidado:** Uma regra para branches não cobre tags, e vice-versa. Sem nenhuma regra, um job de qualquer branch pode pedir o ambiente.

**Aprenda:** [Ambientes e aprovação](../../modules/m07/environments-and-approval/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#deployment-branches-and-tags)

## Environment secrets

Guarda um segredo que só os jobs de um ambiente recebem, depois que as regras dele passam.

**Sintaxe**

```bash
gh secret set NAME --env ENVIRONMENT
```

**Exemplo**

```yaml
environment: production
steps:
  - name: Look for the key
    env:
      WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
    run: test -n "$WAREHOUSE_KEY"
```

**Cuidado:** O job o lê com o mesmo `secrets.NAME`. Se ele esquece `environment`, recebe o segredo do repositório com esse nome ou um texto vazio.

**Aprenda:** [Ambientes e aprovação](../../modules/m07/environments-and-approval/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#environment-secrets)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Artefatos, cache e pacotes](../artifacts-cache-and-packages/README.pt-BR.md) · [Próxima: Actions na linha de comando](../actions-command-line/README.pt-BR.md)
