# Publicar em um registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar uma imagem no registry do GitHub com o token do job, só a partir da branch principal ou de uma tag

## Pré-requisitos

[Construir a imagem](../building-the-image/README.pt-BR.md), com o workflow `image.yml` no seu repositório de prática.

## Conceitos

Um registry é um servidor que guarda imagens. O GitHub tem um, o `ghcr.io`, e um job pode publicar lá com o próprio token, sem nenhuma senha sua. Publicar é a primeira coisa deste guia que pessoas de fora do repositório podem receber, então cada escolha tem um motivo:

- **Quem:** só o job que publica tem `packages: write`. O job que constrói executa código de pull requests, então ele só lê.
- **Quando:** só a partir da `main`. Um pull request constrói, testa e para aí. Um projeto que publica por tag usa `startsWith(github.ref, 'refs/tags/v')` no mesmo lugar.
- **O quê:** a imagem que foi testada. Ela viaja como artefato, como o pacote.
- **Nome:** `ghcr.io/dono/repositorio`, só com letras minúsculas. A conta `Ana` precisa escrever `ana`.
- **Ligação:** o label `org.opencontainers.image.source` tem o endereço do repositório, e o GitHub o usa para [ligar as duas páginas](https://docs.github.com/en/packages/learn-github-packages/connecting-a-repository-to-a-package).

## Exemplos

No `image.yml`, primeiro acrescente o label ao comando que constrói:

```yaml
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
```

Depois acrescente duas etapas no fim do job `image` e o job `publish` depois dele:

```yaml
      - name: Save the tested image
        run: docker save --output image.tar stockline:test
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
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose the name
        id: name
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
      - name: Publish the tested image
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker load --input image.tar
          docker tag stockline:test "$IMAGE"
          docker push "$IMAGE"
```

`--password-stdin` recebe o token por um pipe, então ele não aparece na lista de processos. `${GITHUB_REPOSITORY,,}` é o jeito do Bash de escrever em minúsculas. A tag da imagem é o commit.

## Resultados esperados

No pull request, o `publish` é pulado. Depois que você o junta à `main`, o job roda. Nada foi publicado no GitHub para esta aula. Executamos o workflow com o act e um registry com login na nossa própria máquina, com o endereço dele no lugar de `ghcr.io` e cópias no lugar do artefato. O job `publish` mostrou, de forma encurtada:

```text
Login Succeeded
Loaded image: stockline:test
The push refers to repository [127.0.0.1:5005/ana/stockline-practice]
```

No GitHub, abra o pacote pelo seu perfil, na aba Packages, e olhe a visibilidade dele. Em dezembro de 2026, a documentação traz duas regras. Um pacote criado por um workflow [recebe a visibilidade do repositório](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions), e o primeiro pacote de uma conta pessoal [é privado](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility). Então não suponha: olhe. Um pacote que se torna público nunca mais pode ser privado.

## Erros comuns

"repository name must be lowercase": o nome tem uma letra maiúscula. Enviar a primeira imagem à mão, da sua máquina: o pacote não fica ligado ao repositório, e o token do job [não tem permissão](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) para enviar a próxima. Construir de novo no job `publish`: a imagem que as pessoas baixam não é a que você testou.

## Segurança

O `docker login` escreve o token em um arquivo do runner, e o próprio Docker avisa disso. O token para de funcionar quando o job termina, e a máquina é descartada. Mesmo assim, deixe neste job só as etapas que publicam: sem checkout, sem testes e sem nenhuma action além do download. Qualquer código ao lado delas poderia usar o mesmo acesso.

## Atividade guiada

O arquivo `practice/m05/publishing-to-a-registry/start/image.yml` publica de outro jeito. O arquivo é vulnerável de propósito: não copie para um repositório antes de consertar. Na pasta do guia:

```bash
python practice/check.py m05/publishing-to-a-registry
```

```text
Checking practice/m05/publishing-to-a-registry/start/image.yml
problem: job publish, step 2: secret inside the command: secrets.GITHUB_TOKEN
problem: permissions.packages: expected (nothing), found write
problem: jobs.publish.permissions.packages: expected write, found (nothing)
problem: jobs.publish.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.publish.steps.1.run: expected echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin, found docker login ghcr.io --username "$GITHUB_ACTOR" --password "${{ secrets.GITHUB_TOKEN }}"
problem: jobs.publish.steps.2.run: expected echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT", found echo "image=ghcr.io/$GITHUB_REPOSITORY:latest" >> "$GITHUB_OUTPUT"
Result: 6 problem(s).
```

Responda antes de consertar:

1. Qual job tem mais acesso do que precisa, e de quem é o código que roda nele?
2. O que este arquivo faz quando você abre um pull request a partir de uma branch do mesmo repositório?
3. O repositório é `Ana/stockline-practice`. Qual etapa fica vermelha? E se a conta fosse `ana`, o que você perderia com a tag `latest`?

Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#publicar-em-um-registry).

## Resumo

Um job testa e só lê. Outro, só na `main`, recebe a imagem testada, faz login com o token do job e a publica com um nome em minúsculas e o commit como tag.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Construir a imagem](../building-the-image/README.pt-BR.md) · [Próxima: Tags, digests e labels](../tags-digests-and-labels/README.pt-BR.md)
