# M06: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Escolher uma versão

| Item | Depois de 0.2.0 | Depois de 1.4.2 | Quem percebe |
|---|---|---|---|
| 1 | 0.3.0 | 1.5.0 | Só quem quer a lista nova |
| 2 | 0.3.0 | 2.0.0 | Quem envia entregas grandes: um pedido válido passa a ser recusado |
| 3 | 0.3.0 | 2.0.0 | Todo script que lê o texto |
| 4 | 0.2.1 | 1.4.3 | Quem monitora o serviço, e para melhor |
| 5 | 0.3.0 | 2.0.0 | Quem já usa um código assim |
| 6 | 0.2.1 ou nenhuma release | 1.4.3 ou nenhuma release | Ninguém: o Stockline é uma API e um comando, não uma biblioteca |

O item 5 parece uma correção. A regra era estranha, mas estava escrita, e um cliente que a segue deixa de funcionar. O item 6 seria uma quebra em um projeto que outros programas importam. O mesmo diff pode merecer números diferentes, porque o contrato é diferente.

[Voltar para a aula](../choosing-a-version/README.pt-BR.md)

## Uma só fonte da versão

1. Ele lê `__version__` do código e põe um `v` na frente. Então compara o código com ele mesmo. A tag real nunca entra, e o workflow nem começa com uma tag: ele roda a cada mudança da `main`.
2. Entre o código e o changelog. Se alguém aumenta o número e esquece as notas, ele fica vermelho. Isso é útil na `main`, mas não substitui a verificação da tag.
3. Comece com `tags: ["v*"]`, tire `TAG` de `github.ref_name` e confira antes de construir qualquer coisa. Se a verificação vem depois, já existe um pacote com o número errado, e uma etapa seguinte pode publicá-lo por engano.

Com o arquivo inicial, uma tag v0.3.0 no código 0.2.0 dá isto, em uma máquina Linux:

```text
v0.2.0: the tag, the code and the changelog agree
```

O número da mensagem não é o que você enviou. O arquivo corrigido está [aqui](../../../practice/m06/one-source-of-version/answer/release-check.yml).

[Voltar para a aula](../one-source-of-version/README.pt-BR.md)

## Changelog e notas de release

A versão é 0.3.0, porque a mudança de `/stock` pode quebrar um cliente. Os commits `test` e `ci` ficam de fora: ninguém que usa o Stockline os percebe. O `refactor` entra, e primeiro. O título dele diz que nada mudou para quem usa, e isso é falso. Uma seção possível:

```text
## 0.3.0 - 2027-01-15

### Changed

- **May break your client:** `/stock` now answers `{"items": {"BOLT-M8": 10}}`. Before, the quantities were at the first level.

### Added

- `GET /movements` lists the movements of the stock, newest first.

### Fixed

- `/health` answers 503 when the database cannot be read. Before, the connection closed without an answer.

### What to do

- If you read `/stock`, read the field `items` before you update. Nothing else needs a change.
```

Na primeira vez, o programa para e não escreve nenhum arquivo, porque o código ainda tem o número antigo. Depois que você muda `__version__` para `0.3.0`, ele aceita:

```text
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0
v0.3.0: the tag, the code and the changelog agree
```

O programa confere se as notas existem, não se são boas. "Várias melhorias" também passaria. Só uma pessoa que lê consegue ver isso.

[Voltar para a aula](../changelog-and-notes/README.pt-BR.md)

## Uma release a partir de uma tag

1. Recebem o programa com o erro. Sem `needs`, os dois jobs começam juntos, e a release não espera os testes. A execução fica vermelha depois que a página já está pública, porque não há `--draft`.
2. Uma release chamada v0.3.0 cujo programa responde 0.2.0. O job `package` encontra o desacordo, e ninguém espera por ele.
3. Não. O job `release` constrói o dele. No Stockline os bytes seriam iguais, porque o build é reproduzível. Na maioria dos projetos ninguém pode prometer isso, e nada aqui compara os dois.

A permissão também está no lugar errado. Com `contents: write` no topo, o job que executa os testes pode escrever no repositório, e também qualquer código que um teste chame. O arquivo inicial ainda usa `--generate-notes`, então ninguém lê o que fazer antes de atualizar. O arquivo corrigido está [aqui](../../../practice/m06/release-from-a-tag/answer/release.yml). O verificador só lê o texto: ele não prova que a release funciona nem que o workflow é seguro.

[Voltar para a aula](../release-from-a-tag/README.pt-BR.md)

## Promover o mesmo artefato

Parte um. Ele ainda roda e diz a mesma versão, mas é outro arquivo:

```text
stockline 0.2.0
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

Uma versão é um nome que o arquivo diz sobre si mesmo. O checksum é calculado a partir do conteúdo. Para saber se dois ambientes rodam a mesma coisa, compare o segundo. Execute `python tools/package.py` de novo para ter um pacote bom.

Parte dois. A produção não espera a homologação: ela precisa só de `package`, então começa ao mesmo tempo e pode terminar antes da falha. Ela também baixa o código e constrói o próprio arquivo. O que a homologação experimentou, bom ou ruim, não diz nada sobre esse arquivo.

Depois do conserto, a produção precisa dos dois jobs: `staging` pela ordem, e `package` porque um job só lê os outputs dos jobs do próprio `needs`. O arquivo corrigido está [aqui](../../../practice/m06/promoting-the-same-artifact/answer/promotion.yml).

[Voltar para a aula](../promoting-the-same-artifact/README.pt-BR.md)

## Releases que podem ser repetidas

1. Arquivo inicial: o grupo `release` é o mesmo para toda tag, e `cancel-in-progress: true` corta a execução da v0.2.0. Fica um rascunho pela metade, e ninguém vê uma falha, só uma execução cancelada. Corrigido: cada tag tem o próprio grupo, e as duas terminam.
2. Arquivo inicial: ele cria um segundo rascunho. Depois, o envio encontra um dos dois rascunhos pelo nome da tag, e você não escolhe qual. Se for o antigo, ele para, porque sem `--clobber` um arquivo que já existe é um erro. Corrigido: ele mantém o único rascunho e envia os dois arquivos de novo.
3. Arquivo inicial: ele tenta criar e enviar de novo, para uma release que as pessoas já usam, e nunca compara nada. Corrigido: ele compara os dois arquivos e não muda nada. Verde significa "a página já tem exatamente estes arquivos".

A comparação do caso 3 funciona porque o build é reproduzível. Em um projeto em que cada build dá outros bytes, ela ficaria vermelha sem um problema real, e seria melhor parar com uma mensagem. O arquivo corrigido está [aqui](../../../practice/m06/repeatable-releases/answer/release.yml).

[Voltar para a aula](../repeatable-releases/README.pt-BR.md)

## Corrigir uma release

1. O antigo. O `git pull` traz o commit novo da `main` e não diz nada sobre a tag:

```text
c002bc3 release 0.2.0
```

2. Termina com código 1. O Git se recusa a trocar uma tag que já existe:

```text
 ! [rejected]        v0.2.0     -> v0.2.0  (would clobber existing tag)
```

3. O novo, "fix 0.2.0". Então duas pessoas com a "v0.2.0" têm programas diferentes, e só uma delas teve um aviso, depois de pedir as tags. Os números dos seus commits são diferentes destes.
4. Por exemplo: "Não use esta versão: ela pode registrar uma retirada duas vezes. Atualize para a v0.2.1; se você usou a v0.2.0, compare o estoque com a contagem física." O erro é inventado. As duas linhas dizem o que acontece, qual versão é boa e o que fazer com o passado.

[Voltar para a aula](../correcting-a-release/README.pt-BR.md)
