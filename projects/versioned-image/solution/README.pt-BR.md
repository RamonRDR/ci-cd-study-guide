# Versioned Image: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`versioned-image.yml`](../../../practice/m09/versioned-image/answer/versioned-image.yml)

```yaml
name: Versioned image
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    outputs:
      version: ${{ steps.source.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the only image of this run
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:candidate --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
      - name: Start it and wait until it is healthy
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:candidate
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Try one real operation
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
      - name: Save the tested image
        run: docker save --output image.tar stockline:candidate
      - name: Keep the tested image
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: image
          path: image.tar
          if-no-files-found: error
          retention-days: 1

  publish:
    needs: image
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: write
    outputs:
      image: ${{ steps.push.outputs.image }}
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose a name that no other run can have
        id: name
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$VERSION-${GITHUB_SHA::12}-$GITHUB_RUN_NUMBER.$GITHUB_RUN_ATTEMPT" >> "$GITHUB_OUTPUT"
      - name: Take the tested image
        run: docker load --input image.tar
      - name: Publish it and keep its digest
        id: push
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag stockline:candidate "$IMAGE"
          docker push "$IMAGE"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"

  trace:
    needs: [image, publish]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: read
    env:
      IMAGE: ${{ needs.publish.outputs.image }}
      VERSION: ${{ needs.image.outputs.version }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Run what was published
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 "$IMAGE"
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Go from the container back to the commit
        run: |
          image="$(docker inspect --format '{{.Config.Image}}' stockline)"
          label="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}}' stockline)"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' stockline)"
          answer="$(curl -sS -f http://127.0.0.1:8090/version)"
          [[ "$image" == *@sha256:* ]]
          echo "| Question to the container | Answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which image? | $image |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the label? | $label |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the program? | $answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which commit? | $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/commit/$commit |" >> "$GITHUB_STEP_SUMMARY"
          test "$answer" = "{\"version\": \"$VERSION\"}"
          test "$label $commit" = "$VERSION $GITHUB_SHA"
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

## Verificação

```bash
python practice/check.py m09/versioned-image --answer
```

```text
Checking practice/m09/versioned-image/answer/versioned-image.yml
Result: no problem found.
```

Os três jobs rodaram com act e um registro na nossa própria máquina, com o endereço dele no lugar de `ghcr.io` e uma cópia para uma pasta no lugar do artefato. Esta é a tabela de `trace`, com os números longos encurtados:

```text
| Which image? | 127.0.0.1:5009/ana/stockline-practice@sha256:03a2e223... |
| Which version, by the label? | 0.2.0 |
| Which version, by the program? | {"version": "0.2.0"} |
| Which commit? | https://github.com/ana/stockline-practice/commit/ad34075b... |
```

## Decisões

- **De onde vem cada resposta.** O arquivo inicial preenchia a linha do commit com `$GITHUB_SHA`. Esse é o commit da execução, não o da imagem. Quando o rodamos, os três jobs ficaram verdes e a tabela mostrava um commit perfeito, enquanto o label da imagem dizia `unknown`. Agora o valor vem do label, e só a última linha o compara com a execução.
- **O digest tem o seu próprio teste.** `[[ "$image" == *@sha256:* ]]` para o job se alguém trocar o output de volta por uma tag. A tag é para pessoas, o digest é para máquinas.
- **Uma tag que não se repete.** Primeiro pensamos em perguntar ao registro se `0.2.0` já existe. Mas "não existe" e "não consegui perguntar" são ambos erros, e duas execuções podem perguntar no mesmo momento. O número da execução e o da tentativa evitam a pergunta e também levam ao log.
- **Um job separado para `trace`.** Ele começa em uma máquina limpa, sem o código e sem a imagem local. Se a imagem publicada estivesse incompleta ou inacessível para outros, só um job assim perceberia.

Para o teste das duas horas, dois comandos bastam. Coloque o nome ou número do seu container e depois o commit que você receber:

```bash
docker inspect --format '{{json .Config.Labels}}' CONTAINER
git show COMMIT
```

## O que ficou de fora

A imagem não é assinada, e a versão ainda diz `0.2.0` em todas as imagens até alguém aumentá-la: essa decisão pertence a uma release. `trace` roda depois da publicação, então uma imagem ruim fica no registro, sem ser usada. Apagá-la automaticamente exigiria uma permissão que preferimos não dar.

## Extensões

1. Ela pode existir para uma demonstração, se nenhum deployment e nenhum documento de produção a usar. Escreva isso ao lado do comando. Se você não puder garantir, ofereça o nome completo da última release.
2. Primeiro liste o que está rodando e a versão anterior de cada ambiente, por digest: essas ficam, e as imagens de releases também. Apague imagens antigas de commits comuns, poucas de cada vez. Uma tag que parece velha pode apontar para o digest que a produção usa.
3. Uma attestation assinada, verificada com o nome do repositório e do workflow, como em [Atestados de origem](../../../modules/m05/provenance-attestations/README.pt-BR.md). Um label é uma afirmação de quem construiu; uma attestation é uma afirmação que outros podem verificar.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
