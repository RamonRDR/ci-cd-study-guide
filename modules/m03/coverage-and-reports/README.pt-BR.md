# Cobertura e relatórios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar a cobertura de uma execução e explicar o que uma porcentagem mínima não prova

## Pré-requisitos

[Containers de serviço](../service-containers/README.pt-BR.md), com o ambiente virtual ativo e `requirements/dev.txt` instalado.

## Conceitos

A cobertura diz quais linhas rodaram enquanto os testes rodavam. Ela é útil em uma direção: uma linha que nunca rodou com certeza não foi testada. O contrário não é verdade. Uma linha que rodou pode ter um resultado errado que nenhum teste olhou.

No pipeline, separe duas coisas:

- **O relatório** é para as pessoas. Coloque a tabela no resumo da execução e guarde as páginas detalhadas como artefato.
- **O mínimo** é para o código de saída. `coverage report --fail-under=80` termina com código 2 quando o total é menor. Ele percebe que um pedaço grande de código chegou sem testes, e pouco mais.

Escreva o relatório antes de exigir o mínimo. Quando o mínimo falha, é o relatório que explica. Como projetar testes que olham os resultados é assunto do [guia de Testes de Software](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/what-coverage-misses/README.pt-BR.md).

## Exemplos

Crie `.github/workflows/coverage.yml` no seu repositório de prática:

```yaml
name: Coverage
on:
  pull_request:

permissions:
  contents: read

jobs:
  coverage:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Run the tests and measure
        run: python -W error -m coverage run --source app -m unittest discover -s tests
      - name: Write the reports
        if: ${{ !cancelled() }}
        run: |
          coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
          coverage html
      - name: Keep the detailed pages
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: coverage
          path: htmlcov
      - name: Require the minimum
        run: coverage report --fail-under=80
```

`--source app` deixa os testes fora da conta, porque eles sempre rodam e aumentariam o número. A condição `!cancelled()`, do módulo anterior, escreve o relatório também quando um teste falha.

## Resultados esperados

`coverage report -m` mostra na sua máquina os mesmos números do resumo, e também as linhas que não rodaram:

```text
Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
app/__init__.py       1      0   100%
app/server.py        69     13    81%   56, 72-89, 93
app/stock.py         42      3    93%   39, 47-49
-----------------------------------------------
TOTAL               112     16    86%
```

A lista é mais útil que a porcentagem. As linhas 47 a 49 de `stock.py` abrem o PostgreSQL, e o job `postgres` testa essas linhas em outra execução. As linhas 72 a 89 de `server.py` iniciam o servidor de verdade, e nenhum teste desta pasta faz isso. O job foi executado com o act sem a etapa de upload, que só foi conferida na documentação da action.

## Erros comuns

Exigir 100%: as pessoas escrevem testes que rodam linhas e não conferem nada. Subir o mínimo no mesmo pull request que remove código: o número muda sem nenhum teste novo. Comparar a porcentagem de dois projetos: cada um conta coisas diferentes.

## Segurança

As páginas detalhadas contêm o seu código-fonte, e em um repositório público uma pessoa com login pode baixar o artefato. Você também não precisa de um serviço externo nem do token dele para ter um relatório: o resumo da execução basta para começar.

## Atividade guiada

Em `stockline-practice`, em uma branch limpa, meça uma vez e anote o total:

```bash
coverage run --source app -m unittest discover -s tests
coverage report
```

1. Em `tests/test_stock.py`, apague o teste `test_simultaneous_withdrawals_never_go_below_zero`. Em `app/stock.py`, apague a linha que começa com `connection.execute("LOCK TABLE`, que contém a trava dos dois bancos.
2. Preveja o novo total e a cor do job. Depois meça de novo.
3. Traga de volta só o teste com `git restore tests` e execute os testes cinco vezes. O que ele mostra que a porcentagem não mostrou?

Termine com `git restore .` e compare com a [resposta](../answers/README.pt-BR.md#cobertura-e-relatórios).

## Resumo

Publique o relatório onde as pessoas olham, use o mínimo só como alarme e leia as linhas que nunca rodaram. A porcentagem conta linhas que rodaram, não promessas que foram conferidas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Containers de serviço](../service-containers/README.pt-BR.md) · [Próxima: Checks obrigatórios](../required-checks/README.pt-BR.md)
