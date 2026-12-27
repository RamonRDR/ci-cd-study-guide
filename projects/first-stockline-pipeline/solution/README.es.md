# First Stockline Pipeline: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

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

## Verificación

```bash
python practice/check.py m09/first-stockline-pipeline --answer
```

```text
Checking practice/m09/first-stockline-pipeline/answer/checks.yml
Result: no problem found.
```

El archivo se ejecutó con act en una copia de Stockline, como pull request, y quedó en verde con 9 pruebas. Con el error plantado quedó en rojo. El log, acortado, nombra la regla dos veces, en la prueba y en el mensaje:

```text
FAIL: test_refused_withdrawal_changes_nothing (test_stock.StockTests.test_refused_withdrawal_changes_nothing)
AssertionError: NotEnoughStock not raised
Ran 9 tests in 1.143s
FAILED (failures=3)
```

El paso de la versión ya había terminado, así que el resumen decía `stockline 0.2.0` también en la ejecución en rojo. act no muestra el botón, la página del pull request ni el permiso del token: eso viene de la documentación, y tu propia ejecución es la prueba.

## Decisiones

- **Tres eventos.** `pull_request` responde al "antes del merge", `push` con `branches: [main]` responde al "después", y `workflow_dispatch` es el botón. El filtro de rama también evita dos ejecuciones por cada commit de un pull request.
- **Sin `paths`.** Lia dijo "sin importar qué archivo". Un filtro ahorraría segundos y dejaría algunos cambios sin respuesta.
- **La versión antes de las pruebas.** Demuestra que el programa inicia, en menos de un segundo, y queda en el resumen aunque una prueba falle después. Al final necesitaría una condición, que es una cosa más por explicar.
- **`-v` y ningún informe.** Una opción da los nombres que Lia quiere. Una action de informes sería otro programa en el que confiar.

Una buena respuesta a Caio: "Un check que se puede ignorar no protege a nadie: el cambio del viernes habría pasado. Si el robot tiene un problema, lo ejecutamos otra vez y anotamos la causa. Si pasa a menudo, primero reparamos el pipeline."

## Lo que quedó fuera

El check en rojo informa, pero todavía no bloquea el merge: eso necesita una regla en el repositorio, y [Checks obligatorios](../../../modules/m03/required-checks/README.es.md) la construye. No hay revisión de estilo, PostgreSQL ni paquete. Nadie los pidió, y cada uno tiene su módulo.

## Extensiones

1. Un cambio renombra la función `move`, en `app/stock.py`, y todos los lugares que la usan. Otro, hecho al mismo tiempo, agrega un archivo nuevo que llama a `move`. Cada rama está completa por separado. La ejecución de `pull_request` puede haber probado un `main` más antiguo, así que la respuesta segura viene del `push` en `main`.
2. GitHub avisa a la persona que causó la ejecución, según la configuración de esa persona. Lo que falta es un acuerdo: quién mira un `main` en rojo, y en cuánto tiempo. Un nombre en el README cuesta menos que otra herramienta.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
