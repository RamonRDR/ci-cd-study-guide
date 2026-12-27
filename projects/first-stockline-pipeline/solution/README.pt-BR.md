# First Stockline Pipeline: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`checks.yml`](../../../practice/m09/first-stockline-pipeline/answer/checks.yml)

```yaml
name: Checks
on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  checks:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Start the program and show its version
        run: python -m app.server --version >> "$GITHUB_STEP_SUMMARY"
      - name: Run the tests and name each one
        run: python -m unittest discover -s tests -v
```

## Verificação

```bash
python practice/check.py m09/first-stockline-pipeline --answer
```

```text
Checking practice/m09/first-stockline-pipeline/answer/checks.yml
Result: no problem found.
```

O arquivo rodou com act em uma cópia do Stockline, como pull request, e ficou verde com 9 testes. Com o erro plantado, ficou vermelho. O log, encurtado, nomeia a regra duas vezes, no teste e na mensagem:

```text
FAIL: test_refused_withdrawal_changes_nothing (test_stock.StockTests.test_refused_withdrawal_changes_nothing)
AssertionError: NotEnoughStock not raised
Ran 9 tests in 1.143s
FAILED (failures=3)
```

A etapa da versão já tinha terminado, então o resumo dizia `stockline 0.2.0` também na execução vermelha. O act não mostra o botão, a página do pull request nem a permissão do token: isso vem da documentação, e a sua própria execução é a prova.

## Decisões

- **Três eventos.** `pull_request` responde ao "antes do merge", `push` com `branches: [main]` responde ao "depois", e `workflow_dispatch` é o botão. O filtro de branch também evita duas execuções para cada commit de um pull request.
- **Sem `paths`.** Lia disse "seja qual for o arquivo". Um filtro economizaria segundos e deixaria algumas mudanças sem resposta.
- **A versão antes dos testes.** Ela prova que o programa inicia, em menos de um segundo, e fica no resumo mesmo quando um teste falha depois. No final, ela precisaria de uma condição, que é mais uma coisa para explicar.
- **`-v` e nenhum relatório.** Uma opção dá os nomes que a Lia quer. Uma action de relatório seria mais um programa em que confiar.

Uma boa resposta ao Caio: "Um check que pode ser ignorado não protege ninguém: a mudança de sexta-feira teria passado. Se o robô tiver um problema, executamos de novo e anotamos a causa. Se isso acontecer muito, primeiro consertamos o pipeline."

## O que ficou de fora

O check vermelho informa, mas ainda não bloqueia o merge: isso precisa de uma regra no repositório, e [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md) a constrói. Não há verificação de estilo, PostgreSQL nem pacote. Ninguém pediu, e cada um tem o seu módulo.

## Extensões

1. Uma mudança renomeia a função `move`, em `app/stock.py`, e todos os lugares que a usam. Outra, feita ao mesmo tempo, adiciona um arquivo novo que chama `move`. Cada branch está completa sozinha. A execução de `pull_request` pode ter testado um `main` mais antigo, então a resposta segura vem do `push` no `main`.
2. O GitHub avisa a pessoa que causou a execução, de acordo com as configurações dela. O que falta é um acordo: quem olha um `main` vermelho, e em quanto tempo. Um nome no README custa menos que outra ferramenta.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
