# Releases que podem ser repetidas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Tornar segura a repetição de uma release que falhou no meio

## Pré-requisitos

[Promover o mesmo artefato](../promoting-the-same-artifact/README.pt-BR.md), com o workflow `release.yml` de [Uma release a partir de uma tag](../release-from-a-tag/README.pt-BR.md). Os grupos de uma execução estão em [Concorrência](../../m02/concurrency/README.pt-BR.md).

## Conceitos

Uma release é uma sequência: criar a página, enviar um arquivo, enviar outro, publicar. A rede pode falhar entre dois passos quaisquer. O que fica é uma release pela metade, e a reação natural é apertar "Re-run jobs". Uma repetição usa [o mesmo commit e a mesma tag](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), mas não apaga o que a primeira tentativa deixou.

Uma etapa segura não diz "crie". Ela diz "garanta que existe" e olha antes de agir:

| O que existe para esta tag | O que a execução faz |
|---|---|
| Nada | Cria o rascunho e envia os arquivos |
| Um rascunho, completo ou não | Envia todos os arquivos de novo |
| Uma release publicada com os mesmos arquivos | Nada, e termina verde |
| Uma release publicada com outros arquivos | Não muda nada, e termina vermelha |

O rascunho é o espaço em que repetir não custa nada. Depois da publicação, as pessoas podem já ter o arquivo, então ele não deve mudar. O GitHub pode garantir isso: com as [releases imutáveis](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), os arquivos e a tag de uma release publicada ficam travados, enquanto o título e as notas ainda podem ser editados.

## Exemplos

Em `release.yml`, acrescente isto no nível de `on` e `jobs`:

```yaml
concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false
```

Duas execuções da mesma tag agora esperam uma pela outra, e nenhuma é cortada no meio. Duas tags diferentes não esperam. Depois, troque o job `release`:

```yaml
  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Look at what already exists
        id: state
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Create the draft only if nothing exists
        if: steps.state.outputs.draft == ''
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md
      - name: Put every file in the draft
        if: steps.state.outputs.draft != 'false'
        run: gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber
      - name: A published release must have the same files
        if: steps.state.outputs.draft == 'false'
        run: |
          gh release download "$TAG" --pattern stockline.pyz --pattern SHA256SUMS --dir published
          cmp published/SHA256SUMS dist/SHA256SUMS
          cmp published/stockline.pyz dist/stockline.pyz
```

Por que não `gh release view "$TAG"`? Ele termina com erro quando a release não existe e também quando a rede falha, e os dois casos precisam de respostas diferentes. A lista só dá um texto vazio quando conseguiu olhar e não achou nada entre as 100 releases mais novas. O valor vai para uma variável antes do `echo`, porque um erro dentro de `echo "$( )"` não pararia a etapa.

## Resultados esperados

As duas versões do workflow foram executadas com o act e com o nosso pequeno script no lugar do `gh`, que copia o comportamento que lemos no código do `gh` 2.89.0. Fizemos o script falhar ao enviar `SHA256SUMS` e executamos tudo de novo. Isto é o que ficou:

```text
release.yml of the lesson "A Release from a Tag"
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz
                     draft v0.2.0 with stockline.pyz and SHA256SUMS
release.yml of this lesson
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz and SHA256SUMS
```

Com `--draft`, o `gh release create` não procura um rascunho anterior, então a primeira versão deixa dois com o mesmo nome. Um está incompleto, e uma pessoa cansada pode publicar justamente esse.

Depois que o rascunho foi marcado como publicado, uma terceira execução terminou verde sem alterá-lo. O act não faz duas execuções esperarem uma pela outra, então o grupo vem da documentação. Com outro checksum na página, a terceira execução terminou vermelha. O mesmo aconteceu com a lista certa e um pacote alterado ou ausente, e por isso a etapa compara os dois arquivos. Este é o primeiro caso:

```text
published/SHA256SUMS dist/SHA256SUMS differ: byte 1, line 1
```

## Erros comuns

Esconder com `|| true` o erro de um arquivo que já existe: uma falha real também fica verde. Usar `--clobber` em uma release publicada: ele apaga o arquivo antes de enviar o novo, então uma falha deixa o lugar vazio. Esperar demais: uma execução pode ser repetida [por 30 dias](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) depois da primeira.

## Segurança

Para travar o que você publica, abra Settings, encontre a seção Releases e ative [Enable release immutability](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes). Ela só vale para as releases publicadas a partir daí, então a sua v0.2.0 não fica travada. O GitHub também assina uma declaração com a tag, o commit e os arquivos, e `gh release verify` a confere. Essas regras foram lidas em dezembro de 2026 e não foram testadas aqui.

## Atividade guiada

`practice/m06/repeatable-releases/start/release.yml` foi "melhorado" por alguém, e ele olha o estado sem usá-lo. Na pasta do guia:

```bash
python practice/check.py m06/repeatable-releases
```

```text
Checking practice/m06/repeatable-releases/start/release.yml
problem: concurrency.group: expected release-${{ github.ref }}, found release
problem: concurrency.cancel-in-progress: expected false, found true
problem: jobs.release.steps.3.if: expected steps.state.outputs.draft == '', found (nothing)
problem: jobs.release.steps.4.if: expected steps.state.outputs.draft != 'false', found (nothing)
problem: jobs.release.steps.4.run: expected gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber, found gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS
problem: jobs.release.steps.5.if: expected steps.state.outputs.draft == 'false', found (nothing)
Result: 6 problem(s).
```

Preveja o que fica em cada caso, com o arquivo inicial e com o corrigido:

1. A tag v0.2.1 chega enquanto a release da v0.2.0 está enviando os arquivos.
2. O rascunho tem um dos dois arquivos, e alguém executa o job de novo.
3. A release foi publicada ontem, e alguém executa o job de novo por engano.

Compare com a [resposta](../answers/README.pt-BR.md#releases-que-podem-ser-repetidas).

## Resumo

Olhe o que existe, faça só o que falta e nunca mude o que foi publicado. Trabalhe em um rascunho, uma execução por vez para cada tag, e uma falha no meio custa só mais uma execução.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Promover o mesmo artefato](../promoting-the-same-artifact/README.pt-BR.md) · [Próxima: Corrigir uma release](../correcting-a-release/README.pt-BR.md)
