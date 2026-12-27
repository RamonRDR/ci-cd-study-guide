# Fixar actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fixar o commit exato de cada action por SHA ou lockfile e dizer o que fica de fora

## Pré-requisitos

[Pull requests de forks](../pull-requests-from-forks/README.pt-BR.md) e [Usar actions](../../m01/using-actions/README.pt-BR.md), em que você fixou a primeira action.

## Conceitos

Você já escreve o commit completo de cada action. Isso fixa o código daquele repositório, e só ele. Uma action pode trazer outro código quando roda, e esse código tem as próprias versões:

| O que roda | O SHA no seu arquivo fixa? | O que fixa |
|---|---|---|
| A própria action | Sim | O SHA ou o lockfile |
| Uma action usada dentro dela | Só se quem a fez usou um SHA | O lockfile |
| Um programa que ela baixa | Não | Uma versão exata em `with`, se ela confere o arquivo |
| Uma imagem de container | Não | O digest `@sha256:` |
| A imagem do runner | Não | Nada: `ubuntu-latest` muda |

O lockfile, `.github/workflows/actions.lock`, resolve a segunda linha. O programa que o escreve segue as actions dentro das actions e [registra um commit para cada uma](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). O GitHub executa só o que está registrado. Ele não cobre imagens, downloads nem um workflow reutilizável de outro repositório.

## Exemplos

Primeiro, a linha que surpreende. A action `upload-pages-artifact` é feita de etapas, e uma delas usa outra action. Estas são as linhas em duas versões dela, lidas em 27 de dezembro de 2026:

```text
v3.0.1: uses: actions/upload-artifact@v4
v5.0.1: uses: actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a # v7.0.1
```

Para conferir um commit, pergunte ao repositório da action. O `*` também mostra uma segunda linha que algumas tags têm:

```bash
git ls-remote https://github.com/actions/checkout "refs/tags/v6.0.3*"
```

Para usar um lockfile, você precisa da [GitHub CLI](https://cli.github.com/) com o seu login. A [extensão](https://github.com/github/gh-actions-lock) lê os workflows, escreve o lockfile e depois consegue conferir sem mudar nada:

```bash
gh extension install github/gh-actions-lock
gh actions-lock
gh actions-lock --verify
```

## Resultados esperados

O `git ls-remote` deu isto:

```text
9f698171ed81b15d1823a05fc7211befd50c8ae0	refs/tags/v6.0.3
df4cb1c069e1874edd31b4311f1884172cec0e10	refs/tags/v6.0.3^{}
```

Duas linhas querem dizer que a tag é um objeto com a própria mensagem. O commit é o da linha com `^{}`, e é esse o SHA para usar. Uma tag com uma linha só aponta direto para o commit.

O lockfile não foi gerado para esta aula, porque precisa de um login no GitHub. Esta é uma parte do que a extensão usa no próprio repositório, lida em dezembro de 2026:

```text
workflows:
    '.github/workflows/verify-lockfile.yml':
        - 'actions/checkout@v7.0.1'
dependencies:
    'actions/checkout@v7.0.1':
        ref: 'v7.0.1'
        commit: 'sha1-3d3c42e5aac5ba805825da76410c181273ba90b1'
        owner_id: 44036562
        repo_id: 197814629
```

É o mesmo commit que você usa. Os dois números identificam o dono e o repositório, então outra pessoa que pega um nome abandonado não ocupa o lugar dele. Uma action que usa outras também tem uma lista `uses`.

## Erros comuns

Editar o lockfile à mão: execute a extensão de novo e revise a diferença. Mudar um `uses` e esquecer de executá-la: a action não está no lockfile, e a execução é recusada. Apagar o lockfile para um erro sumir: você também apaga as versões que tinha revisado.

## Segurança

Pegue um SHA no repositório da action, nunca em um fork: o GitHub pode mostrar um commit de um fork [no endereço do original](https://docs.github.com/en/actions/reference/security/secure-use). O `git ls-remote` com a tag evita esse erro. E uma versão fixa não é uma versão boa: alguém ainda precisa ler.

## Atividade guiada

O workflow `practice/m04/pinning-actions/start/tests.yml` executa os testes duas vezes, uma no runner e outra dentro de um container. Três coisas não estão fixadas ou são falsas. Na pasta do guia:

```bash
python practice/check.py m04/pinning-actions
```

```text
Checking practice/m04/pinning-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: job in-container: image without a tag and a digest: container: python:3.12-slim
problem: jobs.test.steps.1.uses: expected actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0, found actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97
problem: jobs.in-container.container: expected python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76, found python:3.12-slim
Result: 4 problem(s).
```

1. A linha do setup-python tem um SHA completo. Use `git ls-remote` para descobrir o que é falso nela.
2. Conserte o arquivo. O digest da imagem está na primeira linha do `stockline/Dockerfile`.
3. Uma pessoa da equipe fixa o `upload-pages-artifact` versão 3.0.1 pelo SHA e diz que está tudo fixo. O que você responde?

Compare com a [resposta](../answers/README.pt-BR.md#fixar-actions).

## Resumo

Um SHA fixa uma action. Para as actions dentro dela, use o lockfile ou leia o `action.yml` dela. Para imagens, use o digest. Confira o SHA com a tag no repositório original, porque o comentário não prova nada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Pull requests de forks](../pull-requests-from-forks/README.pt-BR.md) · [Próxima: Atualizar dependências](../updating-dependencies/README.pt-BR.md)
