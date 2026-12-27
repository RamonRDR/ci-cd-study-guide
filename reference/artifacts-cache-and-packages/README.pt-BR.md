# Artefatos, cache e pacotes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Como guardar arquivos, provar que não mudaram e publicar e encontrar uma imagem.

## if-no-files-found

Decide o que o envio de um artefato faz quando o caminho não tem nenhum arquivo: `warn`, `error` ou `ignore`.

**Sintaxe**

```yaml
if-no-files-found: error
```

**Exemplo**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
```

**Cuidado:** O padrão é `warn`: um build que escreveu em outra pasta deixa uma execução verde sem nenhum pacote.

**Aprenda:** [O que guardar de uma execução](../../modules/m05/what-to-keep/README.pt-BR.md) · [Documentação](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#customization-if-no-files-are-found)

## retention-days

Escolhe por quantos dias o GitHub guarda um artefato. Sem ele, a configuração do repositório decide, normalmente 90 dias.

**Sintaxe**

```yaml
retention-days: NUMBER
```

**Exemplo**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

**Cuidado:** Em um repositório público, 90 dias também é o máximo. O que os usuários vão precisar no ano que vem vai para uma release ou um registry.

**Aprenda:** [O que guardar de uma execução](../../modules/m05/what-to-keep/README.pt-BR.md) · [Documentação](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#retention-period)

## cache-dependency-path

Diz ao `actions/setup-python` qual arquivo decide a chave do cache. Quando o arquivo muda, a chave muda.

**Sintaxe**

```yaml
cache: pip
cache-dependency-path: FILE
```

**Exemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/postgres.txt
```

**Cuidado:** Aponte para a lista com as versões exatas, não para o arquivo curto `.in`. O cache tem só downloads: a etapa que instala continua necessária.

**Aprenda:** [Cache de dependências](../../modules/m03/caching-dependencies/README.pt-BR.md) · [Documentação](https://github.com/actions/setup-python/blob/v7.1.0/README.md#caching-packages-dependencies)

## sha256sum --check

Compara arquivos com os checksums escritos em uma lista e falha se um for diferente.

**Sintaxe**

```bash
sha256sum --check LIST
```

**Exemplo**

```yaml
- name: Check the files that arrived
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Cuidado:** Sem `--check`, o comando só imprime um número e fica sempre verde. A lista encontra um acidente, não um ataque: quem muda o arquivo também pode mudar a lista.

**Aprenda:** [Compartilhar artefatos entre jobs](../../modules/m05/sharing-artifacts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/tutorials/store-and-share-data#validating-artifacts)

## docker login ghcr.io

Abre o registry do GitHub com o token do job, antes de uma imagem ser publicada.

**Sintaxe**

```bash
echo "$TOKEN" | docker login ghcr.io --username USER --password-stdin
```

**Exemplo**

```yaml
- name: Log in to the registry
  env:
    TOKEN: ${{ github.token }}
  run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
```

**Cuidado:** Não escreva o token em `--password`: ele apareceria na lista de processos. Para publicar, o job precisa de `packages: write`.

**Aprenda:** [Publicar em um registry](../../modules/m05/publishing-to-a-registry/README.pt-BR.md) · [Documentação](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-in-a-github-actions-workflow)

## docker push

Envia uma imagem para o registry que está escrito no nome dela.

**Sintaxe**

```bash
docker push ghcr.io/OWNER/NAME:TAG
```

**Exemplo**

```yaml
- name: Publish the tested image
  env:
    IMAGE: ${{ steps.name.outputs.image }}
  run: |
    docker tag stockline:test "$IMAGE"
    docker push "$IMAGE"
```

**Cuidado:** O nome só aceita letras minúsculas. Um push com uma tag que já existe move a tag para a nova imagem, sem nenhum aviso.

**Aprenda:** [Publicar em um registry](../../modules/m05/publishing-to-a-registry/README.pt-BR.md) · [Documentação](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## @sha256:

Indica uma imagem pelo digest, que é calculado a partir do conteúdo e não pode mudar de lugar.

**Sintaxe**

```text
IMAGE:TAG@sha256:DIGEST
```

**Exemplo**

```yaml
container: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Cuidado:** Quando os dois estão escritos, o digest decide e a tag só informa. Faça o deploy com o digest: uma tag pode apontar para outra imagem amanhã.

**Aprenda:** [Tags, digests e labels](../../modules/m05/tags-digests-and-labels/README.pt-BR.md) · [Documentação](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pull-by-digest)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Actions comuns](../common-actions/README.pt-BR.md) · [Próxima: Ambientes e deploys](../environments-and-deployments/README.pt-BR.md)
