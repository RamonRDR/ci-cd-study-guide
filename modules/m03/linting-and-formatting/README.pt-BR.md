# Lint e formatação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Adicionar uma verificação de estilo com versão fixada que falha sem alterar o código

## Pré-requisitos

[Testes no pipeline](../tests-in-the-pipeline/README.pt-BR.md), com o Stockline 0.2.0 inteiro já em um commit no seu repositório de prática.

## Conceitos

As pessoas devem revisar o que uma mudança faz, não onde vai um espaço. Dois programas podem responder antes às perguntas pequenas:

- **Linter:** lê o código sem executar e aponta erros prováveis, como um import que ninguém usa.
- **Formatador:** reescreve o código em um estilo fixo, e ninguém mais discute estilo.

O [Ruff](https://docs.astral.sh/ruff/) faz os dois. Cada comando tem um modo que muda arquivos e um modo que só responde:

| Na sua máquina, para consertar | No pipeline, para julgar |
|---|---|
| `ruff check --fix` | `ruff check` |
| `ruff format` | `ruff format --check` |

A versão também precisa ser fixa. Em julho de 2026, o [Ruff 0.16](https://astral.sh/blog/ruff-v0.16.0) passou de 59 para 413 regras ativas por padrão. Um pipeline que instala "a mais nova" pode ficar vermelho em um dia assim, sem nenhuma mudança no código do projeto.

## Exemplos

Crie um ambiente virtual em `stockline-practice` e instale as ferramentas nas versões do projeto. A próxima aula explica o último comando. No Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements/dev.txt
```

No PowerShell, só a ativação é diferente:

```powershell
.venv/Scripts/Activate.ps1
```

Depois adicione este job ao `tests.yml`, dentro de `jobs` e ao lado de `test`:

```yaml
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Compare the format
        run: ruff format --check
```

A configuração do Stockline é uma linha, em `ruff.toml`: `line-length = 120`. Todo o resto é o padrão da versão fixada.

## Resultados esperados

O job foi executado com o act. As duas últimas etapas mostram:

```text
All checks passed!
10 files already formatted
```

## Erros comuns

Deixar o pipeline consertar o código: o conserto fica em uma máquina que é descartada, e a execução fica verde enquanto a branch continua errada. Começar com uma lista longa de regras em um projeto antigo: comece com poucas, ou ninguém lê o resultado. Calar uma regra no projeto inteiro por causa de uma linha: o Ruff aceita `# noqa: F401` naquela linha, com o motivo ao lado.

## Segurança

Um job que só julga precisa só ler. Se o pipeline enviasse os consertos, ele precisaria de permissão de escrita no repositório, e qualquer código que roda naquele job também teria essa permissão.

## Atividade guiada

Parte um. Crie o arquivo `app/report.py` com este conteúdo, que funciona mas tem dois problemas:

```python
import os


def total( values ):
    return sum(values)
```

Preveja qual comando acha cada problema: `ruff check` ou `ruff format --check`. Execute os dois, depois conserte com os dois comandos da coluna da esquerda e apague o arquivo.

Parte dois. O job em `practice/m03/linting-and-formatting/start/tests.yml` ficava sempre verde, mesmo com aquele arquivo. Na pasta do guia:

```bash
python practice/check.py m03/linting-and-formatting
```

```text
Checking practice/m03/linting-and-formatting/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/dev.txt
problem: missing command: ruff check
problem: missing command: ruff format --check
Result: 3 problem(s).
```

Conserte o arquivo e explique por que ele ficava verde. Compare com a [resposta](../answers/README.pt-BR.md#lint-e-formatação).

## Resumo

O linter procura erros, e o formatador fixa o estilo. Na sua máquina eles podem mudar arquivos. No pipeline eles só respondem, com versão fixa, e a resposta é o código de saída.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes no pipeline](../tests-in-the-pipeline/README.pt-BR.md) · [Próxima: Instalar dependências](../installing-dependencies/README.pt-BR.md)
