# Construir a imagem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir e testar a imagem do Stockline no pipeline antes de publicá-la

## Pré-requisitos

[Builds reproduzíveis](../reproducible-builds/README.pt-BR.md). O Docker é opcional: o job roda no GitHub, e só o teste na sua própria máquina precisa dele.

## Conceitos

O pacote `stockline.pyz` ainda precisa de uma máquina com Python. Uma imagem leva tudo: um Linux pequeno, o Python, as bibliotecas e o programa. Um container é uma imagem em execução. A receita é o arquivo `Dockerfile`, que veio com o Stockline.

Uma imagem construída não é uma imagem que funciona. Antes de publicar, o pipeline faz quatro perguntas:

1. **Ela é construída?** `docker build` termina com código 0.
2. **Está saudável?** O `Dockerfile` tem um `HEALTHCHECK`, um comando que o Docker repete dentro do container. Ele pergunta `/health` à API.
3. **Alguém de fora consegue acessar?** Um pedido do runner passa pela porta publicada.
4. **É a versão certa?** A resposta de `/version` deve ser a do código.

O `Dockerfile` também recebe dois valores, `VERSION` e `REVISION`, por `--build-arg`, e os escreve na imagem como labels. Uma aula mais adiante usa esses valores.

## Exemplos

Crie `.github/workflows/image.yml` em uma branch nova e abra um pull request:

```yaml
name: Image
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
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the image
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
      - name: Start it
        run: docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:test
      - name: Wait until it is healthy
        run: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Ask for the version
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

`timeout 60` limita a espera: a pergunta se repete a cada segundo, e a etapa desiste depois de um minuto. O endereço `127.0.0.1` antes da porta mantém o container fechado para outras máquinas. A última etapa roda também depois de uma falha.

## Resultados esperados

O job foi executado com o act e um Docker de verdade. Depois das linhas do build:

```text
healthy
{"version": "0.2.0"}
stockline
```

A última linha é o nome do container que foi removido. A etapa do log não aparece, porque nada falhou. A resposta de saúde levou cerca de cinco segundos, que é o intervalo entre duas perguntas no `Dockerfile`.

## Erros comuns

Esperar com `sleep 10`: é demais em um dia bom e pouco em um dia ruim. Mostrar a versão sem comparar: uma pessoa precisa ler o log para ver o erro. Esquecer de remover o container: o GitHub descarta a máquina, mas na sua a próxima execução para com "The container name is already in use".

## Segurança

Nunca passe uma senha por `--build-arg`: ela pode ficar no histórico da imagem, e quem baixa a imagem consegue ler. O arquivo `.dockerignore` do Stockline deixa tudo de fora, menos o código e a lista de pacotes, então um `.env` esquecido não entra na imagem. Este job executa código de um pull request, por isso ele só lê e não publica nada.

## Atividade guiada

Parte um. Alguém muda `STOCKLINE_HOST=0.0.0.0` para `STOCKLINE_HOST=127.0.0.1` no `Dockerfile`, porque "é mais seguro". Sem executar nada, diga qual etapa do exemplo falha e quais etapas depois dela ainda rodam.

Parte dois. Na pasta do guia:

```bash
python practice/check.py m05/building-the-image
```

```text
Checking practice/m05/building-the-image/start/image.yml
problem: missing command: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
problem: missing command: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
problem: missing command: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
problem: jobs.image.steps.7.if: expected always(), found (nothing)
Result: 4 problem(s).
```

O arquivo inicial fica verde com o Stockline de hoje. Para cada um dos quatro problemas, descreva um dia em que ele causa um dano. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#construir-a-imagem).

## Resumo

Construa, espere a saúde com um limite, pergunte de fora, compare a versão, mostre o log se algo falhou e sempre limpe. Só uma imagem que passou por tudo isso merece ser publicada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Builds reproduzíveis](../reproducible-builds/README.pt-BR.md) · [Próxima: Publicar em um registry](../publishing-to-a-registry/README.pt-BR.md)
