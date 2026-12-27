# Pipeline with PostgreSQL: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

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

## Verificación

```bash
python practice/check.py m09/pipeline-with-postgresql --answer
```

```text
Checking practice/m09/pipeline-with-postgresql/answer/database.yml
Result: no problem found.
```

Ejecutamos los dos archivos con act y una propuesta que renombra la columna. Con el archivo inicial, los cuatro jobs quedaron en verde. Con la respuesta, las 5 pruebas de PostgreSQL todavía pasaron, y estas son las líneas que importan, acortadas:

```text
[Database/tests] 🏁  Job succeeded
[Database/old-data] 🏁  Job succeeded
[Database/upgrade ]   | psycopg.errors.UndefinedColumn: column "units" does not exist
[Database/upgrade ]   ❌  Failure - Main The new code reads it and records one more
[Database/database]   ❌  Failure - Main Skipped is not good enough
```

act necesitó cuatro adaptaciones: el artefacto fue una copia a una carpeta, el código anterior vino de un repositorio local, los jobs con base de datos corrieron uno después del otro porque comparten una máquina, y el contenedor se encontró por su puerto, porque act 0.2.99 deja `job.services.db.id` vacío. En GitHub, [la documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context) promete ese valor. En una prueba aparte, `psql` con una tabla equivocada terminó con código 0, y con `ON_ERROR_STOP=1` terminó con código 3.

## Decisiones

- **De quién es el código que escribe.** Sin `ref`, el checkout trae la propuesta en los dos jobs, así que el código nuevo lee lo que escribió el código nuevo. `github.base_ref` existe solo en un pull request, y `github.event.before` es el commit anterior en un push.
- **Dos jobs y un archivo.** Cada job tiene su propio servicio, así que los datos no viajan solos. Un job con dos checkouts también funciona y es más rápido, pero el segundo código podría usar por accidente un archivo o un paquete del primero. Elegimos la separación limpia; un equipo pequeño puede elegir la otra.
- **Comparar con el éxito.** El archivo inicial busca la palabra `failure`. Cuando falla `old-data`, `upgrade` se omite, y `database` ni siquiera tenía `old-data` en `needs`. Recibía "success skipped" y habría quedado en verde.
- **`tests` no espera a nadie.** Dos respuestas independientes llegan antes, y una falla no esconde la otra.

## Lo que quedó fuera

Tres movimientos no muestran si un cambio es lento en una tabla grande, y un bloqueo de algunos minutos en producción pasaría aquí. La contraseña está escrita en el archivo porque la base es desechable y vive solo en el job. Una real nunca va en un workflow.

## Extensiones

1. Al menos tres. Primero agrega `units`, vacía, y escribe en las dos columnas mientras lees `change`. Después llena las filas anteriores y lee `units`. Al final, cuando estés seguro de no volver atrás, quita `change`. Cada uno lee los datos que escribió el anterior. [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md) simula las cuatro versiones.
2. No. El archivo sería un artefacto que otras personas pueden descargar, y lo leería código de un pull request. En su lugar, observa la forma de los datos reales y agrega casos inventados que la tengan: un movimiento negativo, un `sku` muy largo, miles de filas.
3. Si el código anterior puede leer lo que escribe el nuevo. Los mismos dos jobs, con los dos códigos intercambiados, lo responderían. Agrégalo cuando un rollback sea parte de tu plan.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
