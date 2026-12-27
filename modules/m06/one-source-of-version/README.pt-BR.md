# Uma só fonte da versão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Parar uma release quando a tag, o código e o changelog não concordam

## Pré-requisitos

[Escolher uma versão](../choosing-a-version/README.pt-BR.md) e o repositório de prática com o ruleset de [Checks obrigatórios](../../m03/required-checks/README.pt-BR.md).

## Conceitos

O mesmo número aparece em vários lugares: a tag, o código, o changelog, o pacote, o label da imagem. Se as pessoas digitam o número em cada um, um dia eles não concordam. Aí um arquivo chamado 0.3.0 responde "0.2.0", e ninguém sabe o que está rodando.

Dê um papel a cada lugar:

- **Uma fonte:** no Stockline, `__version__` em `app/__init__.py`. Ela muda em um pull request, então alguém a revisa.
- **Cópias feitas por um programa:** o pacote contém `app`, então leva o número junto. O `VERSION` da imagem também deve ser lido do código, nunca digitado.
- **Lugares que uma pessoa escreve:** a tag e o changelog. Um programa não pode inventá-los, mas pode compará-los com a fonte e parar.

Algumas ferramentas fazem o contrário e tiram o número da tag. Também funciona. O que não funciona é ter duas fontes.

## Exemplos

O Stockline tem um pequeno programa para isso, `tools/check_release.py`, e um `CHANGELOG.md`. Se o seu repositório de prática não tem os dois, crie uma branch e copie o projeto de novo, com o comando de [Testes no pipeline](../../m03/tests-in-the-pipeline/README.pt-BR.md). Em `stockline-practice`, pergunte três vezes:

```bash
python tools/check_release.py v0.2.0
python tools/check_release.py v0.3.0
python tools/check_release.py 0.2.0
```

Em um workflow que começa por uma tag, a tag vem do GitHub, por `env`:

```yaml
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG"
```

`github.ref_name` é o nome curto, `v0.2.0`. `github.ref` é o longo, `refs/tags/v0.2.0`, e o programa o recusa.

## Resultados esperados

O primeiro comando termina com código 0 e os outros dois com código 1, em uma máquina Linux:

```text
v0.2.0: the tag, the code and the changelog agree
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
release stopped: the tag must be like v0.2.0, found '0.2.0'
```

A mensagem diz o nome de cada lugar que não concorda. Só com "erro de versão", a próxima pessoa teria que abrir três arquivos.

## Erros comuns

Deixar o pipeline mudar o número e fazer o push de um commit: a `main` recusa um push direto, e o commit testado deixa de ser o lançado. Conferir no fim, depois que o pacote existe: faça isso primeiro, porque leva menos de um segundo. Criar a tag antes de juntar o pull request que aumenta o número: a verificação para a release, e você fica com uma tag errada para apagar.

## Segurança

O nome de uma tag é um texto que alguém escolheu. Passe-o por `env` e entre aspas, nunca com `${{ }}` no meio de um comando. O programa também aceita só uma forma, um `v` e três números.

## Atividade guiada

Uma equipe escreveu `practice/m06/one-source-of-version/start/release-check.yml`. Por meses ele ficou sempre verde e, mesmo assim, a tag v0.3.0 entregou um programa que diz 0.2.0. Na pasta do guia:

```bash
python practice/check.py m06/one-source-of-version
```

```text
Checking practice/m06/one-source-of-version/start/release-check.yml
problem: on.push.tags: expected ["v*"], found (nothing)
problem: on.push.branches: expected (nothing), found ["main"]
problem: jobs.check.steps.2.env.TAG: expected ${{ github.ref_name }}, found (nothing)
Result: 3 problem(s).
```

1. De onde o arquivo inicial tira o `TAG`, e o que ele compara de verdade?
2. Que desacordo esse arquivo ainda consegue encontrar?
3. Conserte-o. Por que a verificação precisa vir antes do pacote?

Compare com a [resposta](../answers/README.pt-BR.md#uma-só-fonte-da-versão).

## Resumo

Um lugar é o dono do número, programas o copiam e uma verificação compara o que as pessoas escrevem. Uma verificação precisa de dois valores independentes: se os dois vêm do mesmo arquivo, ela fica sempre verde.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolher uma versão](../choosing-a-version/README.pt-BR.md) · [Próxima: Changelog e notas de release](../changelog-and-notes/README.pt-BR.md)
