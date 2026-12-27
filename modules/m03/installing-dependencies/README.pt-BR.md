# Instalar dependências

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar versões exatas com hashes para que toda execução teste os mesmos pacotes

## Pré-requisitos

[Lint e formatação](../linting-and-formatting/README.pt-BR.md), com o ambiente virtual ativo em `stockline-practice`.

## Conceitos

Cada job começa sem os seus pacotes e instala tudo de novo. Se a lista só diz `psycopg`, a execução de hoje e a do mês que vem podem testar códigos diferentes. Aí uma falha aparece em um pull request que não tem nada a ver com ela.

Existem três níveis de precisão:

- **Um nome:** você recebe a versão mais nova do momento.
- **Uma versão, `==3.3.10`:** você fixa aquele pacote, mas não os que ele traz junto.
- **Uma versão e um hash para cada pacote:** o pip recusa um arquivo cujo conteúdo não é um dos que você registrou.

O Stockline usa o terceiro nível, com dois arquivos para cada grupo. Você escreve o curto, `requirements/postgres.in`, com uma linha. Uma ferramenta resolve o resto e escreve `requirements/postgres.txt`. Os dois vão para o repositório, e o pipeline instala só a partir do segundo.

## Exemplos

Esta é a única linha de `postgres.in` e, depois, as primeiras linhas de `postgres.txt`:

```text
psycopg[binary]==3.3.10
```

```text
psycopg==3.3.10 \
    --hash=sha256:29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972 \
    --hash=sha256:a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
```

O arquivo longo foi escrito pelo [uv](https://docs.astral.sh/uv/). Você só precisa deste comando para mudar uma versão. A opção `--universal` mantém os pacotes do Linux e do Windows no mesmo arquivo:

```bash
uv pip compile --universal --python-version 3.12 --generate-hashes requirements/postgres.in -o requirements/postgres.txt
```

Todos instalam do mesmo jeito, no notebook e no job:

```bash
python -m pip install --require-hashes -r requirements/postgres.txt
```

## Resultados esperados

Em um job executado com o act, com Python 3.12, a etapa mostra, entre outras linhas:

```text
Ignoring tzdata: markers 'sys_platform == "win32"' don't match your environment
Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
```

Você pediu um pacote e recebeu três. No Windows há um quarto, `tzdata`. Os quatro estão no arquivo.

## Erros comuns

Gerar o arquivo com `pip freeze`: ele registra o que a sua máquina tem, incluindo coisas que o projeto não usa, e não escreve hashes. Editar o arquivo longo à mão: mude o curto e gere de novo. Instalar mais um pacote em um comando separado, sem hash: esse pacote escapa da regra.

## Segurança

Um hash prova que o arquivo é o que você registrou. Ele não prova que o arquivo era bom naquele dia. Antes de aceitar uma versão nova, leia o que mudou. A [documentação do pip](https://pip.pypa.io/en/stable/topics/secure-installs/) explica esse modo e seus limites.

## Atividade guiada

Este comando confere tudo e não instala nada:

```bash
python -m pip install --dry-run --ignore-installed --require-hashes -r requirements/postgres.txt
```

Faça cada mudança abaixo em `requirements/postgres.txt`, uma por vez. Preveja se o pip aceita, execute o comando e desfaça com `git restore requirements`:

1. Mude `psycopg==3.3.10` para `psycopg==3.3.9` e mantenha os hashes.
2. Adicione a linha `idna==3.10` no fim do arquivo.
3. Apague o primeiro hash de `psycopg`, a linha que contém `29583a16`.

Compare com a [resposta](../answers/README.pt-BR.md#instalar-dependências).

## Resumo

Escreva os poucos pacotes que você quer, deixe uma ferramenta registrar cada versão e hash, e instale só a partir desse registro. Assim, duas execuções do mesmo commit testam os mesmos pacotes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lint e formatação](../linting-and-formatting/README.pt-BR.md) · [Próxima: Cache de dependências](../caching-dependencies/README.pt-BR.md)
