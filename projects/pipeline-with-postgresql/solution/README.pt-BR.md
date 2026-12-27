# Pipeline with PostgreSQL: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`database.yml`](../../../practice/m09/pipeline-with-postgresql/answer/database.yml)

```yaml
name: Database
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Run the PostgreSQL tests
        env:
          STOCKLINE_TEST_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: python -W error -m unittest discover -s tests_postgres

  old-data:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - name: Bring the code that is already accepted
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          ref: ${{ github.base_ref || github.event.before }}
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: The old code records three movements
        env:
          STOCKLINE_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: python -c "import os; from app.stock import Stock; s = Stock(os.environ['STOCKLINE_DB']); s.move('BOLT-M8', 40); s.move('BOLT-M8', -15); s.move('NUT-M8', 7)"
      - name: Take the data out of the database
        env:
          DATABASE: ${{ job.services.db.id }}
        run: docker exec "$DATABASE" pg_dump --username postgres --no-owner postgres > old-stock.sql
      - name: Keep the data for the next job
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: old-stock
          path: old-stock.sql
          if-no-files-found: error
          retention-days: 1

  upgrade:
    needs: old-data
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Bring the old data
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: old-stock
      - name: Put the old data in this database
        env:
          DATABASE: ${{ job.services.db.id }}
        run: docker exec --interactive "$DATABASE" psql --username postgres --quiet --set ON_ERROR_STOP=1 postgres < old-stock.sql
      - name: The new code reads it and records one more
        env:
          STOCKLINE_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: |
          python -c "import os; from app.stock import Stock; s = Stock(os.environ['STOCKLINE_DB']); assert s.quantities() == {'BOLT-M8': 25, 'NUT-M8': 7}, s.quantities(); assert s.move('BOLT-M8', -5) == 20"

  database:
    needs: [tests, old-data, upgrade]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Skipped is not good enough
        env:
          RESULTS: ${{ join(needs.*.result, ' ') }}
        run: test "$RESULTS" = "success success success"
```

## Verificação

```bash
python practice/check.py m09/pipeline-with-postgresql --answer
```

```text
Checking practice/m09/pipeline-with-postgresql/answer/database.yml
Result: no problem found.
```

Rodamos os dois arquivos com act e uma proposta que renomeia a coluna. Com o arquivo inicial, os quatro jobs ficaram verdes. Com a resposta, os 5 testes do PostgreSQL ainda passaram, e estas são as linhas que importam, encurtadas:

```text
[Database/tests] 🏁  Job succeeded
[Database/old-data] 🏁  Job succeeded
[Database/upgrade ]   | psycopg.errors.UndefinedColumn: column "units" does not exist
[Database/upgrade ]   ❌  Failure - Main The new code reads it and records one more
[Database/database]   ❌  Failure - Main Skipped is not good enough
```

O act precisou de quatro adaptações: o artefato foi uma cópia para uma pasta, o código antigo veio de um repositório local, os jobs com banco rodaram um depois do outro porque dividem uma máquina, e o container foi encontrado pela porta, porque o act 0.2.99 deixa `job.services.db.id` vazio. No GitHub, [a documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context) promete esse valor. Em um teste separado, o `psql` com uma tabela errada terminou com código 0, e com `ON_ERROR_STOP=1` terminou com código 3.

## Decisões

- **De quem é o código que escreve.** Sem `ref`, o checkout traz a proposta nos dois jobs, então o código novo lê o que o código novo escreveu. `github.base_ref` só existe em um pull request, e `github.event.before` é o commit anterior em um push.
- **Dois jobs e um arquivo.** Cada job tem o seu serviço, então os dados não viajam sozinhos. Um job com dois checkouts também funciona e é mais rápido, mas o segundo código poderia usar por acidente um arquivo ou um pacote do primeiro. Escolhemos a separação limpa; uma equipe pequena pode escolher a outra forma.
- **Comparar com sucesso.** O arquivo inicial procura a palavra `failure`. Quando `old-data` falha, `upgrade` é pulado, e `database` nem listava `old-data` em `needs`. Ele recebia "success skipped" e teria ficado verde.
- **`tests` não espera ninguém.** Duas respostas independentes chegam mais cedo, e uma falha não esconde a outra.

## O que ficou de fora

Três movimentos não mostram se uma mudança é lenta em uma tabela grande, e um bloqueio de alguns minutos em produção passaria aqui. A senha está escrita no arquivo porque o banco é descartável e vive só no job. Uma senha real nunca vai em um workflow.

## Extensões

1. Pelo menos três. Primeiro adicione `units`, vazia, e escreva nas duas colunas enquanto lê `change`. Depois preencha as linhas antigas e leia `units`. Por último, quando tiver certeza de que não vai voltar, remova `change`. Cada um lê os dados que o anterior escreveu. [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md) simula as quatro versões.
2. Não. O arquivo seria um artefato que outras pessoas podem baixar, e o código de um pull request o leria. Em vez disso, observe a forma dos dados reais e adicione casos inventados com essa forma: um movimento negativo, um `sku` muito longo, milhares de linhas.
3. Se o código antigo consegue ler o que o novo escreve. Os mesmos dois jobs, com os dois códigos trocados, responderiam. Adicione isso quando um rollback fizer parte do seu plano.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
