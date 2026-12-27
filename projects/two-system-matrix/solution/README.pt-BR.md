# Two-System Matrix: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`systems.yml`](../../../practice/m09/two-system-matrix/answer/systems.yml)

```yaml
name: Systems
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ${{ matrix.os }}
    timeout-minutes: 10
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.12", "3.13", "3.14"]
        exclude:
          - os: windows-latest
            python: "3.14"
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ matrix.python }}
      - name: Run the tests
        run: python -m unittest discover -s tests
      - name: Record one delivery in a file
        env:
          STOCKLINE_DB: ${{ runner.temp }}/systems.db
        run: python -c "import os; from app.stock import Stock; print(Stock(os.environ['STOCKLINE_DB']).move('BOLT-M8', 10))"

  systems:
    needs: tests
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Every combination must have passed
        env:
          RESULT: ${{ needs.tests.result }}
        run: test "$RESULT" = "success"
```

## Verificação

```bash
python practice/check.py m09/two-system-matrix --answer
```

```text
Checking practice/m09/two-system-matrix/answer/systems.yml
Result: no problem found.
```

O act criou cinco jobs, três no Ubuntu e dois no Windows. Ele não tem uma máquina Windows, então pulou esses dois. O nosso laboratório só tem o Python 3.12, então os outros dois jobs do Ubuntu falharam ao instalar o Python. Isso deu um teste útil: a primeira combinação terminou verde, e `systems` ficou vermelho.

```text
[Systems/tests-1] 🏁  Job succeeded
[Systems/tests-3] 🏁  Job failed
[Systems/tests-5] 🏁  Job failed
[Systems/systems]   ❌  Failure - Main Every combination must have passed
```

O comando sobre o caminho responde `D:\tmp\systems.db`. O pipeline deste guia roda os dois comandos da resposta no Ubuntu e no Windows, com um arquivo na pasta atual. O `runner.temp` real do Windows fica para a sua própria execução provar.

## Decisões

- **O caminho.** No Windows, `/tmp` é a pasta `tmp` na raiz da unidade atual, e ninguém a criou. O SQLite cria um arquivo, nunca uma pasta. `runner.temp` é uma pasta que existe em todo runner e é limpa a cada job. Criar `/tmp` antes esconderia o mal-entendido.
- **`exclude` em vez de uma lista de cinco pares.** As duas listas dizem a regra, todos os sistemas e todas as versões, e `exclude` diz a exceção. Cinco pares em `include` também funcionam, mas ninguém veria que um falta de propósito.
- **`success`, e não "diferente de `failure`".** O resultado de uma matriz também pode ser `cancelled` ou `skipped`. Comparar com o único valor bom fecha todas essas portas.
- **O que a cópia tinha perdido.** O job do Windows tinha `-p "test_stock.py"`, então os testes do servidor nunca rodavam lá. Provavelmente alguém adicionou isso enquanto procurava a etapa vermelha. Na matriz, a mudança de um comando chega aos dois sistemas.

## O que ficou de fora

O programa de etiquetas em si não é testado: ele é de um fornecedor, e fictício. O macOS não aparece porque nenhum usuário o tem. Os service containers dos próximos módulos precisam de Linux, então ficam fora desta matriz.

## Extensões

1. Remova `exclude`, em um pull request que só faça isso. Se a nova combinação ficar vermelha, o pull request mostra, e o `main` continua como estava. Atualize os computadores do balcão só depois do merge.
2. Ganha-se algum tempo em cada pull request. Perde-se o aviso antes do merge: um erro que só existe no Windows é descoberto no `main`, quando todos já o têm. É uma escolha justa se os erros do Windows são raros e alguém realmente olha o `main`. Aqui eles ficaram vermelhos por meses, então mantenha os dois.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
