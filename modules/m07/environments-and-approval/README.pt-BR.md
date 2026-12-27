# Ambientes e aprovação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Proteger um ambiente com uma aprovação e limitar qual branch ou tag chega a ele

## Pré-requisitos

[O que um deploy muda](../what-a-deployment-changes/README.pt-BR.md).

## Conceitos

Até agora, quem junta uma mudança à `main` também decide tudo o que vem depois. Para a produção, você quer mais uma pergunta, feita pouco antes de acontecer: isto pode ir agora? No GitHub, essa pergunta pertence a um ambiente. Ele é um nome com regras, e um job entra nele com a chave `environment`.

O job não começa antes de todas as regras serem cumpridas. Em dezembro de 2026, repositórios públicos têm [todas estas](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) no plano gratuito:

| Regra | O que faz |
|---|---|
| Required reviewers | Até seis pessoas ou equipes ficam na lista, e uma aprovação basta |
| Prevent self-review | Quem iniciou o deploy não pode aprová-lo |
| Wait timer | Espera uma quantidade de minutos, até 30 dias |
| Deployment branches and tags | Só entram os nomes que você listar |

Um ambiente também tem as próprias variáveis e os próprios segredos. O mesmo nome, por exemplo `WAREHOUSE`, pode ter um valor em `staging` e outro em `production`, e um segredo só chega ao job depois da aprovação. Um job que ninguém aprova [falha depois de 30 dias](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments).

## Exemplos

Em Settings, abra Environments e crie dois, `staging` e `production`:

1. Nos dois, em "Deployment branches and tags", escolha "Selected branches and tags" e adicione a branch `main`.
2. Em `production`, marque "Required reviewers" e adicione você. Aqui você trabalha sozinho, então deixe "Prevent self-review" desligado, ou ninguém poderia aprovar. Em uma equipe, ligue.
3. Nos dois, adicione a variável de ambiente `WAREHOUSE`, com o valor `test` em um e `main` no outro.

Depois, leve o `.github/workflows/approval.yml` para a `main` por pull request e aperte "Run workflow":

```yaml
name: Approval
on:
  workflow_dispatch:

permissions: {}

jobs:
  staging:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: staging
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"

  production:
    needs: staging
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"
```

## Resultados esperados

Pela documentação, `staging` roda na hora, e `production` mostra "Waiting". Abra a execução, aperte "Review deployments", selecione o ambiente e escolha "Approve and deploy" ou "Reject". Uma recusa faz a execução falhar.

O act não conhece ambientes: aqui ele rodou os dois jobs sem perguntar nada, com um só valor de `WAREHOUSE` para os dois. Então as regras desta aula foram lidas na documentação, e só você pode vê-las funcionando.

## Erros comuns

Escrever o nome com um erro: o GitHub [cria o ambiente que falta](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments), sem regra nenhuma, e o job roda. Esperar que um ambiente faça os deploys esperarem uns pelos outros: isso é trabalho do `concurrency`, e os dois [não são ligados](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments). Aprovar uma execução antiga que ficou esquecida: a produção volta para uma versão mais velha. Recuse.

## Segurança

Por padrão, quem administra pode pular as regras. Desligue "Allow administrators to bypass configured protection rules" em `production`. A aprovação também só vale o quanto a pessoa lê: antes de apertar o botão, olhe o commit, o resultado da homologação e a lista da aula anterior.

## Atividade guiada

O arquivo `practice/m07/environments-and-approval/start/approval.yml` foi escrito com pressa. Na pasta do guia:

```bash
python practice/check.py m07/environments-and-approval
```

```text
Checking practice/m07/environments-and-approval/start/approval.yml
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.production.needs: expected staging, found (nothing)
problem: jobs.production.environment: expected production, found prod
problem: jobs.production.concurrency.cancel-in-progress: expected false, found true
Result: 4 problem(s).
```

1. Com o arquivo inicial e os seus dois ambientes, alguém pede uma aprovação? O que você encontra depois em Settings?
2. O que o job `staging` mostra?
3. Conserte o arquivo. No seu repositório, crie uma branch `try-approval` a partir da `main`, faça o push e rode o workflow nela. Preveja o resultado antes.

Apague a branch e compare com a [resposta](../answers/README.pt-BR.md#ambientes-e-aprovação).

## Resumo

Um ambiente segura um job até as regras serem cumpridas, e só então entrega os segredos. Liste quem aprova e quais branches podem entrar, escreva o nome exato e use `concurrency` para a ordem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que um deploy muda](../what-a-deployment-changes/README.pt-BR.md) · [Próxima: Deploy em homologação](../deploying-to-staging/README.pt-BR.md)
