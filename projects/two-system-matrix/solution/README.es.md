# Two-System Matrix: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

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

## Verificación

```bash
python practice/check.py m09/two-system-matrix --answer
```

```text
Checking practice/m09/two-system-matrix/answer/systems.yml
Result: no problem found.
```

act creó cinco jobs, tres en Ubuntu y dos en Windows. No tiene una máquina Windows, así que omitió esos dos. Nuestro laboratorio solo tiene Python 3.12, así que los otros dos jobs de Ubuntu fallaron al instalar Python. Eso dio una prueba útil: la primera combinación terminó en verde, y `systems` quedó en rojo.

```text
[Systems/tests-1] 🏁  Job succeeded
[Systems/tests-3] 🏁  Job failed
[Systems/tests-5] 🏁  Job failed
[Systems/systems]   ❌  Failure - Main Every combination must have passed
```

El comando sobre la ruta responde `D:\tmp\systems.db`. El pipeline de esta guía ejecuta los dos comandos de la respuesta en Ubuntu y Windows, con un archivo en la carpeta actual. El `runner.temp` real de Windows queda para que lo demuestre tu propia ejecución.

## Decisiones

- **La ruta.** En Windows, `/tmp` es la carpeta `tmp` en la raíz de la unidad actual, y nadie la creó. SQLite crea un archivo, nunca una carpeta. `runner.temp` es una carpeta que existe en todos los runners y se limpia en cada job. Crear `/tmp` antes escondería el malentendido.
- **`exclude` en lugar de una lista de cinco pares.** Las dos listas dicen la regla, todos los sistemas y todas las versiones, y `exclude` dice la excepción. Cinco pares en `include` también funcionan, pero nadie vería que uno falta a propósito.
- **`success`, y no "distinto de `failure`".** El resultado de una matriz también puede ser `cancelled` o `skipped`. Comparar con el único valor bueno cierra todas esas puertas.
- **Lo que había perdido la copia.** El job de Windows tenía `-p "test_stock.py"`, así que las pruebas del servidor nunca corrían allí. Probablemente alguien lo agregó mientras buscaba el paso en rojo. En la matriz, el cambio de un comando llega a los dos sistemas.

## Lo que quedó fuera

El programa de etiquetas en sí no se prueba: es de un proveedor, y ficticio. macOS no aparece porque ningún usuario lo tiene. Los service containers de los módulos siguientes necesitan Linux, así que quedan fuera de esta matriz.

## Extensiones

1. Quita `exclude`, en un pull request que solo haga eso. Si la nueva combinación queda en rojo, el pull request lo muestra y `main` sigue como estaba. Actualiza las computadoras del mostrador solo después del merge.
2. Se gana algo de tiempo en cada pull request. Se pierde el aviso antes del merge: un error que existe solo en Windows se descubre en `main`, cuando todos ya lo tienen. Es una elección justa si los errores de Windows son raros y alguien realmente mira `main`. Aquí estuvieron en rojo durante meses, así que conserva los dos.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
