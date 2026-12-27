# Tagged Release: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`release.yml`](../../../practice/m09/tagged-release/answer/release.yml)

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false

jobs:
  candidate:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The commit must be in the history of main
        run: git merge-base --is-ancestor HEAD origin/main
      - name: The tag, the code and the changelog must agree
        run: python tools/check_release.py "$TAG" --notes notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - name: The package must answer the version of the tag
        run: test "$(python dist/stockline.pyz --version)" = "stockline ${TAG#v}"
      - name: Write where the package came from
        working-directory: dist
        run: |
          echo "commit $GITHUB_SHA" > BUILD.txt
          echo "run $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID attempt $GITHUB_RUN_ATTEMPT" >> BUILD.txt
          sha256sum BUILD.txt >> SHA256SUMS
      - name: Put the notes beside the files
        run: cp notes.md dist
      - name: Keep the candidate
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: candidate
          path: dist
          if-no-files-found: error

  draft:
    needs: candidate
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - name: Bring the candidate
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: candidate
          path: dist
      - name: Check every file that arrived
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Look for a release of this tag
        id: found
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Never touch a release that is public
        if: steps.found.outputs.draft == 'false'
        run: echo "::error title=Already published::$TAG is public. Correct it with a new version." && exit 1
      - name: Throw away the draft of an earlier attempt
        if: steps.found.outputs.draft == 'true'
        run: gh release delete "$TAG" --yes
      - name: Create the draft with every file
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/BUILD.txt dist/SHA256SUMS
      - name: Bring back what GitHub received
        run: gh release download "$TAG" --dir received
      - name: It must be equal to the candidate
        run: cmp received/SHA256SUMS dist/SHA256SUMS && cd received && sha256sum --check --strict SHA256SUMS
```

## Verificação

```bash
python practice/check.py m09/tagged-release --answer
```

```text
Checking practice/m09/tagged-release/answer/release.yml
Result: no problem found.
```

Rodamos com act, com uma cópia para uma pasta no lugar do artefato e um pequeno script nosso no lugar do `gh`, que guarda "releases" em uma pasta. Então isto prova a ordem e as decisões, não a permissão nem a página do GitHub. Estes foram os casos:

| Caso | Resultado |
|---|---|
| Nada existe | Verde, um rascunho com três arquivos |
| O envio falha em `SHA256SUMS` | Vermelho, meio rascunho |
| A mesma tag de novo | Verde, o meio rascunho foi trocado por um completo |
| A release é pública | Vermelho, e todos os arquivos dela continuaram iguais |
| A tag está em um commit fora do `main` | Vermelho antes de construir qualquer coisa |

O arquivo inicial, com uma release pública, a apagou, criou outra com o mesmo nome, publicou na hora e ficou verde. Essa foi a ligação de novembro. O código do `gh` que lemos em dezembro de 2026 confirma que `delete` e `download` também encontram um rascunho pela tag.

## Decisões

- **Parar, e não comparar.** Em [Releases que podem ser repetidas](../../../modules/m06/repeatable-releases/README.pt-BR.md), uma execução sobre uma release pública comparava os arquivos, porque a construção dava os mesmos bytes. `BUILD.txt` tem o número da execução, então uma comparação ficaria sempre vermelha e não diria nada. Uma mensagem clara é melhor.
- **Refazer o rascunho.** Ninguém usa um rascunho, então apagá-lo não prejudica ninguém, e uma única execução escreve todos os arquivos. Enviar só o arquivo que falta misturaria o `BUILD.txt` de duas execuções. O que se perde é qualquer texto que uma pessoa editou no rascunho: as notas pertencem ao `CHANGELOG.md`.
- **O histórico do `main`.** A tag é um nome que qualquer pessoa com acesso de escrita pode colocar em qualquer commit. `git merge-base --is-ancestor HEAD origin/main` faz a única pergunta que importa: este commit passou pelos pull requests?
- **Perguntar ao pacote.** `check_release.py` lê a versão no código-fonte. A etapa depois da construção pergunta ao arquivo que os clientes vão rodar. A primeira é sobre a intenção, a segunda é sobre o resultado.

## O que ficou de fora

Um administrador ainda pode apagar uma release pública à mão. Um ruleset de tags protege a tag, e [Corrigir uma release](../../../modules/m06/correcting-a-release/README.pt-BR.md) o cria. A lista de releases lê as 100 mais novas: em um repositório com mais, aumente o número. Os arquivos não são assinados.

## Extensões

1. A execução vermelha está certa. Publique uma nova versão com a correção e marque a página antiga para que ninguém a instale. O checksum que um cliente anotou deve continuar verdadeiro, também para uma versão ruim.
2. Sim, só com o commit e a versão, que são iguais em toda execução. Você perde o link para o log. É uma escolha justa: um dia o GitHub apaga as execuções antigas, e o commit fica.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
