# Changelog e notas de release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever notas que dizem ao usuário o que mudou, o que pode quebrar e o que fazer

## Pré-requisitos

[Uma só fonte da versão](../one-source-of-version/README.pt-BR.md).

## Conceitos

Commits são escritos para quem mantém o código. Notas são escritas para quem usa o programa e tem cinco minutos antes de atualizar. Essa pessoa tem três perguntas:

1. O que mudou para mim?
2. O que pode parar de funcionar?
3. O que eu preciso fazer, e quando?

O changelog é um arquivo do repositório com uma seção por versão, a mais nova no topo. O [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) sugere títulos comuns, como Added, Changed, Fixed e Security. O Stockline acrescenta "What to do" (o que fazer) para a terceira pergunta.

As notas de release são a seção de uma versão, mostrada na página da release. Não escreva duas vezes: o pipeline recorta a seção do arquivo. Assim, as notas foram revisadas no mesmo pull request que o código e dizem o mesmo nos dois lugares.

O GitHub também consegue [gerar notas](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes): uma lista dos pull requests juntados e de quem contribuiu. É um bom lembrete para você, antes de escrever. Ela não responde às perguntas 2 e 3.

## Exemplos

A mesma mudança, como commit e como nota:

```text
commit: refactor(server): wrap quantities in items
note:   May break your client: /stock now answers {"items": {"BOLT-M8": 10}}.
        Before, the quantities were at the first level.
        If you read /stock, read the field items before you update.
```

Agora recorte as notas da 0.2.0 do changelog do Stockline, em `stockline-practice`:

```bash
python tools/check_release.py v0.2.0 --notes dist/notes.md
```

## Resultados esperados

O arquivo `dist/notes.md` tem só a seção do topo, sem o título:

```text
### Added

- Stockline can keep its data in PostgreSQL: put an address that starts with `postgresql://` in `STOCKLINE_DB` and install `requirements/postgres.txt`.

### What to do

- Nothing, if you use SQLite. The file `stockline.db` of version 0.1.0 still works, and no library is needed.
- Stockline does not copy data from SQLite to PostgreSQL. A new database starts empty.
```

"Nada" também é uma resposta, e muitas vezes é a que as pessoas procuram. A frase sobre `stockline.db` foi testada: um arquivo escrito pela 0.1.0 foi lido e alterado pela 0.2.0. A última linha diz o que o programa não faz, antes que alguém descubra isso com dados reais.

## Erros comuns

Copiar a lista de commits: quem lê precisa adivinhar o que importa. "Várias correções e melhorias": diz que algo mudou e esconde o quê. Colocar a quebra no fim, depois de dez itens pequenos: ela vem primeiro ou em negrito. Deixar as notas para o dia da release: escreva cada linha no pull request que faz a mudança, enquanto você lembra.

## Segurança

Notas são públicas. Quando você corrige uma vulnerabilidade, diga quais versões são afetadas e qual é segura, mas não dê uma receita para explorá-la. Nunca copie para elas o nome de um cliente, um endereço interno ou uma linha de log com dados.

## Atividade guiada

Estes são os commits desde a 0.2.0, inventados para esta atividade:

```text
feat(server): list movements with GET /movements, newest first
refactor(server): wrap quantities in items
fix(server): answer 503 in /health when the database cannot be read
test: cover the largest movement
ci: cache pip downloads
```

1. Decida a versão e quais commits não devem aparecer nas notas.
2. Em `stockline-practice`, em uma branch nova, escreva a seção nova no topo do `CHANGELOG.md`, com a data de hoje na forma `2026-12-27`. Responda às três perguntas.
3. Preveja o que o `check_release.py` diz agora com a sua tag nova e execute-o com `--notes notes.md`. Mude o que falta e execute de novo.

Essas mudanças não existem no código, então não as publique. Termine com `git restore .` e apague `notes.md`. Compare com a [resposta](../answers/README.pt-BR.md#changelog-e-notas-de-release).

## Resumo

Escreva cada nota no pull request da mudança, para quem vai atualizar: o que mudou, o que pode quebrar e o que fazer. O pipeline copia essa seção para a release e nunca a escreve por você.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma só fonte da versão](../one-source-of-version/README.pt-BR.md) · [Próxima: Uma release a partir de uma tag](../release-from-a-tag/README.pt-BR.md)
