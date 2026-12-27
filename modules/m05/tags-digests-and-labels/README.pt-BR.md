# Tags, digests e labels

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Rastrear uma imagem até o commit dela e referi-la pelo digest

## Pré-requisitos

[Publicar em um registry](../publishing-to-a-registry/README.pt-BR.md). Para a atividade, Docker na sua máquina; sem ele, você pode responder lendo.

## Conceitos

Um usuário relata um erro em produção. A primeira pergunta é qual código está rodando lá. Três nomes de uma imagem ajudam, e cada um promete uma coisa diferente:

| | Exemplo | Pode mudar? | Serve para |
|---|---|---|---|
| Tag | `:main`, `:0.2.0` | Sim, um push a move para outra imagem | Achar uma imagem com facilidade |
| Digest | `@sha256:...` | Não, é calculado a partir do conteúdo | Dizer exatamente qual imagem rodar |
| Label | `org.opencontainers.image.revision` | Não, está dentro da imagem | Voltar da imagem ao commit |

Mesmo uma tag que parece fixa, como `0.2.0` ou um commit, é só um nome. Alguém pode enviar outra imagem com ela. Então as pessoas leem a tag, e as máquinas recebem o digest: o deploy usa `nome@sha256:...`, e a imagem que inicia é a que foi testada.

## Exemplos

Acrescente esta etapa no fim do job `publish`, no `image.yml`. Ela move a tag `main` para a imagem nova, pergunta o digest ao registry e o escreve no resumo da execução:

```yaml
      - name: Move the tag main and record the digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
```

`${IMAGE%:*}` é o nome sem a tag. Para voltar de uma imagem ao commit dela, leia os labels, com a sua conta no lugar de `ana`:

```bash
docker pull ghcr.io/ana/stockline-practice:main
docker inspect --format '{{json .Config.Labels}}' ghcr.io/ana/stockline-practice:main
```

Se o pacote é privado, o `docker pull` exige um login antes. Depois passe o valor de `revision` para o `git show`, no seu repositório de prática.

## Resultados esperados

Executamos o job com o act e o registry na nossa própria máquina. A tag do commit e a tag `main` receberam o mesmo digest, porque são dois nomes de uma só imagem. Estes são os labels dela, em linhas separadas e com o commit encurtado:

```text
"org.opencontainers.image.revision":"b0a4b0f056ec..."
"org.opencontainers.image.source":"https://github.com/Ana/Stockline-Practice"
"org.opencontainers.image.title":"stockline"
"org.opencontainers.image.version":"0.2.0"
```

## Erros comuns

Escrever `latest` em um deploy: duas máquinas que iniciam em dias diferentes podem rodar imagens diferentes. Repetir uma execução antiga do workflow: ela move `main` de volta para uma imagem antiga. Construir de novo o mesmo commit para "recuperar" uma imagem: o digest será outro, porque a imagem registra datas. Guarde a primeira.

## Segurança

Um label é um texto que o autor do build escreveu. Qualquer pessoa pode construir uma imagem que diz ter o seu commit. Ele ajuda você a investigar suas próprias imagens e não prova nada sobre a imagem de outra pessoa. A próxima aula acrescenta uma prova.

## Atividade guiada

Use um registry que existe só na sua máquina. Em `stockline-practice`:

```bash
docker run --detach --name registry-test --publish 127.0.0.1:5001:5000 registry:3@sha256:b16f50434f3fc0f545c4b340b166b0d80f229c027859729bff1407396d006586
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=first .
docker push 127.0.0.1:5001/stockline:main
```

A última linha do push mostra um digest. Copie. Depois construa e envie de novo, com `second`:

```bash
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=second .
docker push 127.0.0.1:5001/stockline:main
```

Antes de executar `docker pull` e `docker inspect` como no exemplo, preveja:

1. Qual `revision` tem `127.0.0.1:5001/stockline:main`?
2. `127.0.0.1:5001/stockline@` seguido do primeiro digest ainda existe? Com qual `revision`?
3. O que diz o label `version`, e por quê?
4. A produção iniciou com `:main` na segunda-feira, e uma segunda máquina inicia com `:main` hoje. Como você descobriria que são diferentes?

Termine com `docker rm --force --volumes registry-test` e compare com a [resposta](../answers/README.pt-BR.md#tags-digests-e-labels).

## Resumo

Uma tag é um nome que se move, um digest é o conteúdo, e um label é uma anotação dentro da imagem. Publique com uma tag, faça o deploy com o digest e use o label para achar o commit.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Publicar em um registry](../publishing-to-a-registry/README.pt-BR.md) · [Próxima: Atestados de origem](../provenance-attestations/README.pt-BR.md)
