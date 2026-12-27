# Seu primeiro workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um workflow que executa os testes do Stockline e encontrar o resultado no GitHub

## Pré-requisitos

[Seu repositório de prática](../practice-repository/README.pt-BR.md), com o Stockline já enviado ao GitHub.

## Conceitos

No GitHub Actions, um arquivo de pipeline se chama workflow. É um arquivo YAML dentro da pasta `.github/workflows`; se YAML é novidade para você, o guia de Git tem [uma aula curta](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.pt-BR.md). Cinco palavras bastam para ler um:

- **Evento:** o que inicia o workflow, por exemplo um push. Fica em `on`.
- **Job:** um grupo de etapas que rodam em uma mesma máquina.
- **Runner:** essa máquina. O GitHub entrega uma nova para cada job e a descarta no fim.
- **Step:** um comando (`run`) ou uma action (`uses`).
- **Action:** um programa pronto que alguém publicou para ser usado como etapa.

## Exemplos

Em `stockline-practice`, crie o arquivo `.github/workflows/tests.yml`:

```yaml
name: Tests
on:
  push:
    branches: [main]
  pull_request:

# The job only reads the code.
permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
```

O runner começa vazio. A primeira etapa traz o código, a segunda instala a versão do Python, e só então os testes podem rodar. O número longo depois de `@` é o commit exato da action, então ninguém consegue trocar o que roda. `permissions` limita o job à leitura, e `persist-credentials: false` não deixa uma chave de acesso na pasta.

```bash
git add .github
git commit -m "ci: run the tests"
git push
```

## Resultados esperados

Abra a aba Actions, depois a execução, o job `test` e a etapa "Run the tests". Uma execução verde contém estas linhas, entre outras:

```text
Contents: read
Image: ubuntu-26.04
Ran 9 tests in 1.101s
OK
```

Essas linhas vêm do pipeline deste guia, que executou as mesmas três etapas no GitHub em 27 de dezembro de 2026. O arquivo do exemplo foi conferido, mas não iniciado no GitHub. `ubuntu-latest` é um nome que muda de lugar, então sua imagem pode ser outra.

## Erros comuns

Nada aparece na aba Actions: confira o nome da pasta, `.github/workflows`, e o nome da branch em `on`. "Invalid workflow file": YAML depende da indentação, com espaços e nunca com tabs. Os testes não são encontrados: a etapa que traz o código está faltando ou vem depois.

## Segurança

Uma action roda na mesma máquina que o seu código, com o mesmo acesso. Use poucas, de quem você conhece, e sempre com o commit completo. Sempre defina `timeout-minutes`: sem ele, um job travado pode rodar por [até 6 horas](https://docs.github.com/en/actions/reference/limits).

## Atividade guiada

O arquivo `practice/m00/first-workflow/start/tests.yml`, na pasta do guia, parece quase igual. Ele tem três problemas. Compare com o exemplo sem executar nada e escreva o que cada problema causaria. Depois pergunte ao verificador do guia, que só lê o arquivo:

```bash
python practice/check.py m00/first-workflow
```

A primeira resposta dele é:

```text
Checking practice/m00/first-workflow/start/tests.yml
problem: missing trigger: pull_request
problem: permissions are not declared
problem: job test, step 2: the code is not on the runner yet
Result: 3 problem(s).
```

Conserte o arquivo até não sobrar nenhum problema. Compare com a [resposta](../answers/README.pt-BR.md#seu-primeiro-workflow).

## Resumo

Um evento inicia o workflow, cada job recebe uma máquina nova, e as etapas rodam em ordem. Um bom primeiro workflow traz o código, fixa as versões, lê só o que precisa e tem limite de tempo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu repositório de prática](../practice-repository/README.pt-BR.md) · [Próxima: Conferir workflows localmente](../checking-workflows-locally/README.pt-BR.md)
