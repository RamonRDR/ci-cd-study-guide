# Controlled Deployment: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`deploy.yml`](../../../practice/m09/controlled-deployment/answer/deploy.yml)

```yaml
name: Deploy
run-name: Deploy ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the published image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.1
        type: string
        required: true

permissions:
  contents: read

jobs:
  request:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    outputs:
      image: ${{ steps.image.outputs.image }}
    steps:
      - name: Refuse a request with another form
        env:
          DIGEST: ${{ inputs.digest }}
          VERSION: ${{ inputs.version }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ && "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"

  staging:
    needs: request
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: staging
    concurrency:
      group: stockline-staging
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Rehearse the way back
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: The delivery must still be there
        run: |
          curl -sS -f http://127.0.0.1:8090/stock | grep -F '"BOLT-M8": 10'
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes

  production:
    needs: [request, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        id: new
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Go back if the new version is not good
        if: failure() && steps.new.outcome != 'skipped'
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
          echo "- Image: $image" >> "$GITHUB_STEP_SUMMARY"
          echo "- Commit: $commit" >> "$GITHUB_STEP_SUMMARY"
          echo "- Version: $version" >> "$GITHUB_STEP_SUMMARY"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

[`rollback.yml`](../../../practice/m09/controlled-deployment/answer/rollback.yml)

```yaml
name: Rollback
run-name: Roll back production
on:
  workflow_dispatch:
    inputs:
      reason:
        description: What the users see, in one sentence
        type: string
        required: true

permissions:
  contents: read

jobs:
  production:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ vars.PREVIOUS_IMAGE }}
      VERSION: ${{ vars.PREVIOUS_VERSION }}
    steps:
      - name: The previous image must have a digest
        run: |
          [[ "$STOCKLINE_IMAGE" =~ @sha256:[0-9a-f]{64}$ ]]
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the previous version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Write the reason
        env:
          REASON: ${{ inputs.reason }}
        run: echo "Rolled back by $GITHUB_ACTOR. Reason - $REASON" >> "$GITHUB_STEP_SUMMARY"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
          echo "- Image: $image" >> "$GITHUB_STEP_SUMMARY"
          echo "- Commit: $commit" >> "$GITHUB_STEP_SUMMARY"
          echo "- Version: $version" >> "$GITHUB_STEP_SUMMARY"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

## Verificação

```bash
python practice/check.py m09/controlled-deployment --answer
```

```text
Checking practice/m09/controlled-deployment/answer/deploy.yml, practice/m09/controlled-deployment/answer/rollback.yml
Result: no problem found.
```

Rodamos os arquivos com act, Compose e um registro na nossa própria máquina no lugar de `ghcr.io`. O act não conhece aprovações, ambientes nem concorrência, então essas partes vêm da documentação e a sua própria execução deve mostrá-las. Demos as variáveis à mão.

| Caso | Resultado |
|---|---|
| Versão boa | Verde, e depois do ensaio o estoque continuava com 10 parafusos |
| Digest digitado como `main` | Vermelho em `request`, nada mais começou |
| Versão ruim | Vermelho em `staging`, `production` não começou |
| Versão ruim, só `production` | Voltou em 6,4 segundos, o resumo diz 0.2.0, o job fica vermelho |
| O mesmo com o arquivo inicial | Vermelho, e a 0.2.1 ruim ficou |
| `rollback.yml` | Verde, com o motivo no resumo |

Foi isto que parou a versão ruim. Ela estava saudável e tinha o número certo:

```text
deployment refused: the movement of -1 unit was refused: 409 {'error': 'only 1 in stock'}
```

## Decisões

- **Um ensaio que só inicia não é um ensaio.** O arquivo inicial mudava `VERSION` mas não a imagem, então "voltava" para a versão nova e mostrava uma mensagem feliz. E procurava o nome BOLT-M8, que está lá até com estoque zero.
- **`failure() && steps.new.outcome != 'skipped'`.** Naquela sexta-feira a etapa da versão nova foi um sucesso, e a verificação depois dela falhou. Uma condição que olha só a primeira etapa nunca volta. E sem `failure()`, o GitHub acrescenta `success()` sozinho, então a etapa não roda depois de uma falha. A segunda metade evita um "retorno" quando a produção nunca foi tocada.
- **Vermelho depois de um bom retorno.** Os usuários estão seguros, mas o deployment que alguém pediu não aconteceu. Uma execução verde esconderia isso.
- **Um botão sem digest.** Rejeitamos um campo para a imagem: à noite, as pessoas copiam a linha errada. O preço é que as variáveis precisam ser verdadeiras.
- **Dois arquivos, um grupo.** O grupo `stockline-production` pertence ao lugar, não ao workflow. Um rollback espera um deployment que está rodando, e não o corta no meio.

## O que ficou de fora

Não há servidor real, deployment gradual nem alarme horas depois. O retorno automático deixa um rastro: quando a verificação para no meio, uma unidade do produto inventado `DEPLOY-CHECK` pode ficar no estoque. Vimos isso, e aceitamos, porque nenhum cliente compra esse produto. O rollback também espera a aprovação de `production`; mais de uma pessoa deve poder aprovar.

## Extensões

1. O rollback coloca uma versão mais antiga do que a que você espera, e fica verde. O próximo deployment também parte do "hoje" errado. Compare `CURRENT_IMAGE` com o último resumo antes de aprovar. Não dê ao pipeline um token poderoso só para economizar este minuto; um servidor real pode dizer o que está rodando.
2. "Rehearse the way back" ou a etapa depois dela, no staging: o código antigo encontra os dados do novo. Não faça o deployment. Divida a mudança em passos que as duas versões conseguem ler, como em [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md).
3. Depois. Assim a pessoa aprova com evidência: a versão funcionou e o retorno funcionou. Continua sendo um clique. Uma aprovação antes do staging só diz que alguém estava acordado.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
