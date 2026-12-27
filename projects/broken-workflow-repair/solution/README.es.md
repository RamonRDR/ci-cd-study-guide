# Broken Workflow Repair: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

[`morning.yml`](../../../practice/m09/broken-workflow-repair/answer/morning.yml)

```yaml
name: Morning check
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
    outputs:
      version: ${{ steps.version.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
      - name: Read the version of the code
        id: version
        run: echo "version=$(python -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"

  api:
    needs: tests
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8097"
      STOCKLINE_DB: morning.db
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Start the API
        run: |
          python -m app.server > server.log 2>&1 &
          echo $! > server.pid
      - name: Wait until it answers
        run: curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/health"
      - name: It must have the version of the code
        env:
          VERSION: ${{ needs.tests.outputs.version }}
        run: curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/version" | grep -F "\"$VERSION\""
      - name: Ten bolts enter and four leave
        run: |
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": 10}'
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": -4}'
          test "$(curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/stock")" = '{"BOLT-M8": 6}'
      - name: Show what the API wrote
        if: failure()
        run: cat server.log
      - name: Stop the API
        if: always()
        run: kill "$(cat server.pid)"

  report:
    needs: [tests, api]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    env:
      TESTS: ${{ needs.tests.result }}
      API: ${{ needs.api.result }}
    steps:
      - name: Write the table that the team reads
        run: |
          echo "| Job | Result |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| tests | $TESTS |" >> "$GITHUB_STEP_SUMMARY"
          echo "| api | $API |" >> "$GITHUB_STEP_SUMMARY"
      - name: Both must have passed
        run: test "$TESTS $API" = "success success"
```

## Verificación

```bash
python practice/check.py m09/broken-workflow-repair --answer
```

```text
Checking practice/m09/broken-workflow-repair/answer/morning.yml
Result: no problem found.
```

Con act, los tres jobs del archivo reparado quedaron en verde. Después rompimos la misma regla del stock del tercer log. Ahora `tests` falla, `api` no se inicia, y la tabla llega igual, desde un `report` en rojo:

```text
[Morning check/tests] 🏁  Job failed
| tests | failure |
| api | skipped |
[Morning check/report]   ❌  Failure - Main Both must have passed
```

## Decisiones

El orden en que aparecen los defectos es más útil que una lista de líneas:

| Grupo | Defecto | Qué causa |
|---|---|---|
| Detiene el archivo | `[main` sin el corchete final | No se puede leer nada, así que nada corre |
| Detiene el archivo | `timeout-minutes: 5m` | La clave acepta solo un número |
| Detiene el archivo | `needs: [test, api]` | El job se llama `tests` |
| Paso en rojo | `STOCKLINE_PORT: "8090"` en un paso | Gana al valor del job, así que la API escucha en otro puerto |
| Paso en rojo | La versión va a `GITHUB_ENV` | Se queda en el primer job, y el segundo compara con un texto vacío |
| En verde y mal | Las pruebas dentro de `echo "$( )"` | El paso termina con el código de `echo`, que es cero |
| En verde y mal | Un mensaje después de la comparación del stock | El stock incorrecto se vuelve solo una línea en el log |
| En verde y mal | Un éxito basta en `report` | Una mitad rota se anuncia como buena |
| Momento equivocado | `report` sin `always()` | Ninguna tabla en los días en que importa |
| Momento equivocado | El log de la API sin `failure()` | Se muestra solo cuando nadie lo necesita |
| Momento equivocado | `failure()` en "Stop the API" | Después de un éxito, la API sigue viva |

No reescribimos el archivo, aunque es posible uno más corto. Una reparación se revisa contra la versión anterior, y un diff pequeño deja que las cuatro personas vean qué línea era suya. Un diseño nuevo es otro pull request, en un día tranquilo.

## Lo que quedó fuera

La tabla no dice por qué falló algo: lo dicen los logs. La persona del mostrador todavía tiene que abrir la página de la ejecución, porque nadie le envía la tabla. Las mismas comprobaciones podrían estar en un solo job, pero entonces la primera falla escondería la segunda.

## Extensiones

1. actionlint encuentra el grupo que detiene el archivo, y al principio solo su primer defecto. Los tres del grupo "En verde y mal" son líneas válidas, así que ni la herramienta ni el color los muestra. Solo lo hace un Stockline roto.
2. Por ejemplo: todo cambio de workflow llega por pull request, con una ejecución en verde y una en rojo que demuestra que la comprobación todavía funciona. Cuesta algunos minutos por cambio. Habría detenido el primer grupo enseguida, y el tercero cuando alguien intentara producir la ejecución en rojo.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
