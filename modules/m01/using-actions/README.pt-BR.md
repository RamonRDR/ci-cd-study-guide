# Usar actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir entre uma action e um comando e ler as entradas e a origem de uma action

## Pré-requisitos

[Steps e shells](../steps-and-shells/README.pt-BR.md).

## Conceitos

Uma action é um programa que outra pessoa escreveu, e ela roda com o mesmo acesso que o seu job. Então pergunte primeiro se você precisa dela.

| Use um comando quando | Use uma action quando |
|---|---|
| Uma ou duas linhas fazem o trabalho | O trabalho conversa com o GitHub, como checkout ou cache |
| Você quer rodar a mesma linha na sua máquina | Ela esconde diferenças reais entre sistemas, como instalar o Python |

Cada action tem um arquivo chamado `action.yml` na raiz do repositório dela. Leia três partes: `inputs` são os nomes que você pode escrever em `with`, `default` é o que acontece quando você não escreve nada, e `runs` diz o que é executado.

Depois de `@` vem a versão. Uma tag como `v7` é um nome que o dono pode mover para outro código a qualquer momento. Um SHA de commit completo é o próprio código, e o comentário ao lado é só para as pessoas. O GitHub trata o SHA de uma versão publicada como [a opção mais segura](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses) depois de `@`.

Desde [28 de outubro de 2026](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available), existe outra forma: um lockfile, `.github/workflows/actions.lock`, registra o commit de cada action, e o workflow mantém uma tag legível. Ele é opcional e também cobre as actions usadas dentro de outras. Em dezembro de 2026, a [página de segurança](https://docs.github.com/en/actions/reference/security/secure-use) do GitHub recomenda primeiro o lockfile, e o SHA onde um lockfile não é possível. Este guia fixa por SHA no próprio workflow, para você ver o que roda no arquivo que está lendo.

## Exemplos

Antes de usar uma action, confira qual commit a versão dela tem. Este comando só lê:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
```

Depois abra o arquivo `action.yml` [naquele commit](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/action.yml). Esta é uma parte dele, com descrições curtas:

```yaml
inputs:
  python-version:
    description: "Version range or exact version"
  check-latest:
    description: "Look for the latest version"
    default: false
runs:
  using: 'node24'
  main: 'dist/setup/index.js'
```

## Resultados esperados

O primeiro comando deu isto em 27 de dezembro de 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

`v7` e `v7.1.0` são o mesmo commit hoje. Quando a versão 7.2.0 aparecer, `v7` provavelmente vai mudar para ela, e um workflow que usa `@v7` vai mudar sem um commit no seu repositório.

## Erros comuns

Escrever uma entrada que não existe: o GitHub dá só um aviso, e a action funciona como se você não tivesse escrito nada. Escrever `python-version: 3.10` sem aspas: o YAML lê o número 3.1. Copiar um SHA de um fórum: pegue no repositório da action.

## Segurança

Um SHA fixo evita surpresas, não código ruim: você continua confiando no que aquele commit faz. Ele também envelhece. Revise as versões de tempos em tempos, leia o que mudou e atualize o SHA e o comentário juntos.

## Atividade guiada

Em `practice/m01/using-actions/start/tests.yml`, três coisas sobre as actions estão erradas. Um repositório que não exige SHAs mostraria uma execução verde mesmo assim. Abra o `action.yml` do [checkout](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml) e o do setup-python acima e responda:

1. Qual versão do Python executa os testes?
2. O que o checkout faz com a chave de acesso quando ninguém diz nada?
3. `python -m unittest discover -s tests` é um bom candidato para uma action?

Depois pergunte ao verificador e conserte o arquivo:

```bash
python practice/check.py m01/using-actions
```

```text
Checking practice/m01/using-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: jobs.test.steps.0.with.persist-credentials: expected false, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected 3.12, found (nothing)
Result: 3 problem(s).
```

Compare com a [resposta](../answers/README.pt-BR.md#usar-actions).

## Resumo

Prefira um comando quando ele é curto. Quando usar uma action, leia as entradas e os padrões dela, ache o commit da versão e fixe esse commit com a versão em um comentário.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Steps e shells](../steps-and-shells/README.pt-BR.md) · [Próxima: Execuções manuais e agendadas](../manual-and-scheduled-runs/README.pt-BR.md)
