# Corrigir uma release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Corrigir uma release ruim com uma versão nova em vez de mover a tag

## Pré-requisitos

[Releases que podem ser repetidas](../repeatable-releases/README.pt-BR.md), com a release v0.2.0 publicada no seu repositório de prática.

## Conceitos

A release está pública e tem um erro. A correção tentadora é arrumar o código, mover a tag v0.2.0 para o commit novo e trocar o arquivo. Agora dois programas diferentes se chamam 0.2.0. Quando alguém diz "uso a 0.2.0 e ela falha", ninguém sabe qual das duas.

Uma versão publicada é um fato, então corrija acrescentando outra:

| O que está errado | O que fazer |
|---|---|
| Só o texto das notas | Edite as notas na página e no changelog |
| O programa ou um arquivo | Publique a v0.2.1 pelo mesmo pipeline |
| O programa causa dano, e a correção demora | Marque a v0.2.0 como ruim agora e publique a v0.2.1 depois |
| Há uma senha dentro do pacote | Troque a senha primeiro; depois, a linha acima |

Marcar é melhor que apagar. Se a página some, quem já usa a v0.2.0 não encontra nenhum aviso, e as instalações que a baixam param.

## Exemplos

Para marcar a v0.2.0, edite a release na página dela: ponha o aviso no título e na primeira linha das notas e selecione a opção de pre-release. Uma pre-release nunca é [a "latest"](https://docs.github.com/en/rest/releases/releases#get-the-latest-release), a mais recente. Com o `gh`, o título e a opção são um comando:

```bash
gh release edit v0.2.0 --title "Stockline v0.2.0 (do not use, see v0.2.1)" --prerelease
```

No changelog, a convenção é uma palavra depois da data, `## 0.2.0 - 2026-12-27 [YANKED]` (retirada). A correção é uma mudança comum: um pull request com o conserto, um teste que falha sem ele, `__version__` 0.2.1 e uma seção nova no topo. Depois do merge, envie a tag v0.2.1.

Depois, proteja as tags, para que ninguém mova uma com pressa. Em Settings, abra Rulesets, escolha "New ruleset" e [New tag ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. Dê um nome, deixe-o Active e mantenha vazia a lista de bypass.
2. Nas tags de destino, acrescente o padrão `v*`.
3. Selecione as regras que restringem atualizações e exclusões e que bloqueiam force push. Não restrinja a criação, ou você não consegue enviar a v0.2.1.

## Resultados esperados

Se você envia a tag v0.2.1 e esqueceu de aumentar a versão, a primeira verificação do `release.yml` para a release. O mesmo comando, em uma máquina Linux:

```text
release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
```

Ainda não existe release, mas a tag existe, e o ruleset não deixa movê-la. A saída mais simples é acertar a versão como 0.2.2 e deixar a v0.2.1 sem release. Números não custam nada. A edição da release e o ruleset foram lidos na documentação e na ajuda do `gh` 2.89.0, sem teste no GitHub.

## Erros comuns

Colocar outras mudanças pequenas na correção: quem está com problema quer só o conserto. Publicar a v0.2.1 de um notebook porque é urgente: é o pior momento para pular os testes. Esquecer de dizer na v0.2.1 quem precisa atualizar e o que fazer com os dados que o erro já alterou.

## Segurança

Mover uma tag também é o que um atacante faz: o nome fica, e o conteúdo muda. É o motivo para fixar actions por SHA, e agora você o vê do lado de quem publica. O ruleset impede isso para todos fora da lista de bypass, e uma release imutável também trava os arquivos.

## Atividade guiada

Veja o que uma tag movida causa a outras pessoas, sem o GitHub. Em uma pasta nova e vazia, crie um "servidor" local e um repositório para quem publica (author), publique a v0.2.0 e deixe um colega (colleague) cloná-lo:

```bash
git init --bare --initial-branch=main server.git
git clone server.git author
cd author
git commit --allow-empty -m "release 0.2.0"
git tag v0.2.0
git push origin HEAD:main v0.2.0
cd ..
git clone server.git colleague
```

Agora quem publica "corrige" a release movendo a tag:

```bash
cd author
git commit --allow-empty -m "fix 0.2.0"
git tag -f v0.2.0
git push origin HEAD:main
git push --force origin v0.2.0
cd ../colleague
git pull
git log --oneline -1 v0.2.0
git fetch --tags
```

1. Antes de executar os três últimos comandos, preveja: qual commit é a v0.2.0 para o colega depois do `git pull`? O `git pull` dá algum aviso?
2. O que `git fetch --tags` responde?
3. Qual commit recebe uma pessoa que clona hoje?
4. Escreva as duas linhas que você colocaria na página da v0.2.0 em vez de tudo isso.

Compare com a [resposta](../answers/README.pt-BR.md#corrigir-uma-release) e apague a pasta.

## Resumo

Nunca mude o que tem um nome publicado. Marque a versão ruim, publique a próxima pelo mesmo pipeline e deixe um ruleset recusar que as tags sejam movidas ou apagadas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Releases que podem ser repetidas](../repeatable-releases/README.pt-BR.md)
