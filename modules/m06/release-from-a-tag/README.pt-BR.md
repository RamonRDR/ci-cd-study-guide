# Uma release a partir de uma tag

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar uma release a partir de uma tag com os arquivos que o pipeline testou

## Pré-requisitos

[Changelog e notas de release](../changelog-and-notes/README.pt-BR.md), com `tools/check_release.py` e `CHANGELOG.md` na `main` do seu repositório de prática. O guia de Git mostra [uma release feita à mão](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/github/07-tags-and-releases/README.pt-BR.md).

## Conceitos

Uma release feita à mão depende do que está no notebook de uma pessoa: um arquivo que não foi commitado, um pacote antigo em `dist`, um teste que foi pulado. Nesta aula, a pessoa só decide o momento, com uma tag. O pipeline faz o resto a partir daquele commit.

O workflow tem dois jobs, porque eles precisam de permissões diferentes:

- **`package`** executa o código do projeto: a verificação da versão, os testes e a construção do pacote. Ele só pode ler.
- **`release`** tem `contents: write`, necessário para criar uma release. Ele não baixa o código nem o executa. Recebe os arquivos prontos e publica esses mesmos arquivos.

A release começa como rascunho (draft), que só quem tem acesso de escrita vê. Alguém lê a página e então publica.

## Exemplos

Em uma branch nova de `stockline-practice`, crie `.github/workflows/release.yml`:

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG" --notes dist/notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Create the draft with every file
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          TAG: ${{ github.ref_name }}
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

`gh` é o comando do GitHub e já está no runner. Ele lê o token e o repositório de `GH_TOKEN` e `GH_REPO`. Com `--verify-tag`, ele para se a tag não existe; sem isso, o `gh` cria sozinho uma tag que falta, no último commit da `main`.

Junte o arquivo à `main` por pull request. Depois, faça a sua primeira release:

```bash
git switch main
git pull
python tools/check_release.py v0.2.0
git tag -a v0.2.0 -m "Stockline 0.2.0"
git push origin v0.2.0
```

Quando a execução ficar verde, abra Releases na página do repositório, leia o rascunho, edite-o e escolha "Publish release".

## Resultados esperados

Os comandos foram executados com o act e uma tag v0.2.0. Duas coisas foram trocadas: o envio e o download do artefato, por uma cópia para uma pasta, e o `gh`, por um pequeno script nosso que guarda a "release" em uma pasta. Então isto prova a ordem e os arquivos, não a permissão nem a página do GitHub:

```text
[Release/package]   | v0.2.0: the tag, the code and the changelog agree
[Release/package]   | Ran 9 tests in 1.088s
[Release/package]   | c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
[Release/release]   | stockline.pyz: OK
[Release/release]   Success - Main Create the draft with every file
```

Se o seu código é o Stockline 0.2.0 sem mudanças, o seu `SHA256SUMS` tem o mesmo número. Compare na página da release.

## Erros comuns

Enviar todas as tags locais com `git push --tags`: as antigas vão junto, e com mais de três de uma vez o GitHub [não inicia nada](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push). Criar a tag na sua branch, antes do merge: o commit lançado não é o da `main`. Esperar que uma release publicada pelo workflow inicie outro workflow: o que é feito com `GITHUB_TOKEN` não inicia nenhuma execução, com poucas exceções.

## Segurança

Uma tag pode apontar para um commit que ninguém revisou. Por isso os testes rodam de novo aqui, e por isso o job que pode escrever não executa código do projeto. Quem pode enviar uma tag pode iniciar uma release, então a última aula deste módulo protege as tags.

## Atividade guiada

Outra equipe escreveu `practice/m06/release-from-a-tag/start/release.yml`. Ele também cria uma release com o pacote. Na pasta do guia:

```bash
python practice/check.py m06/release-from-a-tag
```

```text
Checking practice/m06/release-from-a-tag/start/release.yml
problem: permissions: expected {"contents": "read"}, found {"contents": "write"}
problem: jobs.release.permissions: expected {"contents": "write"}, found (nothing)
problem: jobs.release.needs: expected package, found (nothing)
problem: jobs.release.steps.0.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.release.steps.1.run: expected sha256sum --check SHA256SUMS, found (nothing)
problem: jobs.release.steps.2.run: expected gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS, found python tools/package.py
Result: 6 problem(s).
```

Preveja o que os usuários recebem em cada caso, com o arquivo inicial:

1. A tag aponta para um commit com um teste que falha.
2. A tag é v0.3.0, e o código ainda diz 0.2.0.
3. Está tudo certo. O arquivo publicado é o que o job `package` guardou?

Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#uma-release-a-partir-de-uma-tag).

## Resumo

Uma pessoa envia a tag. Um job confere, testa e constrói com acesso de leitura. Outro recebe esses arquivos, com permissão de escrita, e deixa um rascunho para uma pessoa publicar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Changelog e notas de release](../changelog-and-notes/README.pt-BR.md) · [Próxima: Promover o mesmo artefato](../promoting-the-same-artifact/README.pt-BR.md)
