# Deploy em homologação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer o deploy de uma imagem por digest em uma homologação descartável e registrar o que está rodando

## Pré-requisitos

[Ambientes e aprovação](../environments-and-approval/README.pt-BR.md), com os ambientes `staging` e `production`, e o `image.yml` publicando a partir da `main`, como em [Tags, digests e labels](../../m05/tags-digests-and-labels/README.pt-BR.md).

## Conceitos

A homologação, ou staging, é o lugar onde uma versão roda antes da produção, com a mesma imagem e outra configuração. Um bom deploy em homologação responde a duas perguntas, hoje e daqui a três meses.

**Qual imagem?** O job que publica sabe o digest, então ele entrega o nome completo, `ghcr.io/ana/stockline-practice@sha256:...`, como output. O job seguinte recebe esse nome, e ninguém copia nada. Com a tag `main`, outro push poderia trocar a imagem entre os dois jobs.

**O que está rodando?** Pergunte ao container, não ao workflow. O que o arquivo pediu e o que está rodando podem ser diferentes, e só o segundo importa quando algo quebra. Registre três coisas:

- o digest, que diz exatamente qual é a imagem;
- a versão, que as pessoas entendem;
- o commit, que vem do label `revision` e leva ao código.

O GitHub também guarda o próprio registro. Um job com `environment` cria um deployment, e a página [Deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/view-deployment-history) do repositório lista todos. Esse registro tem o commit da execução e não conhece o seu digest, então você precisa dos dois.

## Exemplos

Em uma branch nova, mude o `image.yml` em três lugares. Primeiro, o job `publish` ganha um output, antes dos `steps`:

```yaml
    outputs:
      image: ${{ steps.digest.outputs.image }}
```

Segundo, a última etapa dele ganha um `id` e mais uma linha no fim:

```yaml
      - name: Move the tag main and record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

Terceiro, um job novo no fim do arquivo:

```yaml
  staging:
    needs: publish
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
      STOCKLINE_IMAGE: ${{ needs.publish.outputs.image }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the image to run
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record what is running
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in staging" >> "$GITHUB_STEP_SUMMARY"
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

O checkout está aqui por causa do `compose.yaml`, não para construir. `packages: read` basta para baixar a imagem. Esta homologação é um container dentro do runner: ela existe por alguns segundos, começa com o estoque vazio e não tem endereço na internet.

## Resultados esperados

O workflow rodou com o act e um registry na nossa máquina, com o endereço dele no lugar de `ghcr.io` e cópias no lugar do artefato. Este é o resumo do job, com os números longos encurtados:

```text
### Running in staging
- Image: 127.0.0.1:5007/ana/stockline-practice@sha256:e30044e294ba...
- Commit: a9b82ce498d3...
- Version: {"version": "0.2.0"}
```

O digest é o mesmo que o `publish` escreveu no resumo dele. Compare os dois na sua execução e depois procure o deploy na página Deployments, que o act não tem.

## Erros comuns

Colocar `STOCKLINE_IMAGE` só na etapa que inicia: `docker compose down` lê o mesmo arquivo, também precisa da variável, e a limpeza falha. Dar ao ambiente uma `url` com `127.0.0.1`: o link abre o computador de quem clica, não o runner. Construir a imagem de novo neste job porque "o código já está aqui": a homologação aprovaria uma imagem que ninguém publicou.

## Segurança

O job que faz o deploy só pode ler. Se ele também tivesse `packages: write`, um erro nele poderia trocar a imagem que ele deveria testar. Nunca copie dados reais da produção para a homologação: lá, mais pessoas e mais programas veem esses dados.

## Atividade guiada

O arquivo `practice/m07/deploying-to-staging/start/image.yml` também faz deploy e fica verde na maioria dos dias. Na pasta do guia:

```bash
python practice/check.py m07/deploying-to-staging
```

```text
Checking practice/m07/deploying-to-staging/start/image.yml
problem: missing command: docker compose up --detach --wait --wait-timeout 60
problem: jobs.publish.outputs.image: expected ${{ steps.digest.outputs.image }}, found (nothing)
problem: jobs.staging.permissions: expected {"contents": "read", "packages": "read"}, found {"contents": "read", "packages": "write"}
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.staging.env.STOCKLINE_IMAGE: expected ${{ needs.publish.outputs.image }}, found ghcr.io/ana/stockline-practice:main
problem: jobs.staging.steps.5.if: expected always(), found (nothing)
Result: 6 problem(s).
```

1. Duas mudanças chegam à `main` com um minuto de intervalo. Descreva como a homologação da primeira pode testar a imagem da segunda. O que diz a página da execução?
2. Sem `--wait`, qual etapa fica vermelha quando o programa leva cinco segundos para iniciar?
3. Em que lugar do GitHub este deploy não aparece?

Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#deploy-em-homologação).

## Resumo

O job que publica entrega o digest ao job que faz o deploy. Inicie exatamente essa imagem, espere ela ficar saudável, pergunte ao container o que está rodando, registre digest, versão e commit, e limpe.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ambientes e aprovação](../environments-and-approval/README.pt-BR.md) · [Próxima: Verificações depois do deploy](../checks-after-deployment/README.pt-BR.md)
