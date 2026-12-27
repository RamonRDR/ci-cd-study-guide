# Workflows reutilizables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reutilizar un job completo y limitar los secretos y permisos que recibe

## Prerrequisitos

[Actions compuestas](../composite-actions/README.es.md). El secreto inventado `WAREHOUSE_KEY` viene de [Secretos](../../m04/secrets/README.es.md).

## Conceptos

Una action compuesta agrupa pasos dentro de un job. A veces se repite el job completo: la máquina, el límite de tiempo, los permisos y los pasos. Un workflow reutilizable es un archivo normal en `.github/workflows` con el evento `workflow_call`. Otro workflow lo llama en el lugar de un job.

| | Action compuesta | Workflow reutilizable |
|---|---|---|
| Va en el lugar de | Un paso | Un job |
| Elige la máquina | No, usa la del job | Sí, y puede tener varios jobs |
| Log | Un paso | Cada job y paso |
| Secretos | Solo como entrada | Declarados y pasados por nombre |

El archivo llamado recibe solo lo que cruza la frontera:

- **Los valores** van por `with`. El `env` de quien llama no llega.
- **Los secretos** van uno a uno, por `secrets`. `secrets: inherit` los da todos.
- **Los permisos** solo pueden quedar iguales o bajar. El archivo llamado nunca tiene más de lo que dio quien llama.
- **Los outputs** vuelven por `needs`, como en un job normal.

En diciembre de 2026, los [límites](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations) son diez niveles de llamadas y 50 archivos diferentes en una ejecución.

## Ejemplos

En una rama nueva, crea `.github/workflows/stockline-tests.yml`:

```yaml
name: Stockline tests
on:
  workflow_call:
    inputs:
      python-version:
        description: Python that runs the tests
        type: string
        default: "3.12"
    outputs:
      python-version:
        description: Exact version that was used
        value: ${{ jobs.unit.outputs.python-version }}

permissions:
  contents: read

jobs:
  unit:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      python-version: ${{ steps.python.outputs.python-version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        id: python
        with:
          python-version: ${{ inputs.python-version }}
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

En `tests.yml`, esto reemplaza el job `test` completo:

```yaml
  test:
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: "3.12"
```

Y un segundo archivo, `.github/workflows/next-python.yml`, usa el mismo job para mirar el futuro cada lunes:

```yaml
name: Next Python
on:
  workflow_dispatch:
  schedule:
    - cron: "23 6 * * 1"

permissions:
  contents: read

jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        python: ["3.13", "3.14"]
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: ${{ matrix.python }}
```

## Resultados esperados

Los dos workflows que llaman se ejecutaron con act, el segundo con 3.12 en la matriz, porque nuestra imagen solo tiene esa versión:

```text
[test/Stockline tests/unit]   | Ran 9 tests in 1.120s
[test/Stockline tests/unit] 🏁  Job succeeded
[Tests/result  ] 🏁  Job succeeded
```

En GitHub, el nombre del check pasa a ser `test / unit`. El ruleset no se ve afectado, porque exige `result`, y `needs.test.result` sigue funcionando. Si exigiera `test`, cada pull request esperaría ahora para siempre.

## Errores comunes

Escribir `runs-on`, `steps` o `timeout-minutes` en el job que llama: pertenecen al archivo llamado. Poner el archivo en una subcarpeta de `workflows`: GitHub no busca allí. Hacer todo reutilizable: con un solo llamador, dos archivos son solo más difíciles de leer que uno.

## Seguridad

Un workflow de otro repositorio es código de otras personas con tu token y los secretos que pasas. Llámalo por SHA completo, nunca por `@main`. Para un archivo del mismo repositorio, `./` siempre toma el del mismo commit, así que un pull request prueba su propio cambio.

## Actividad guiada

El equipo tiene un workflow reutilizable, `warehouse-check.yml`, que pide datos a un almacén ficticio. Empieza así:

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
    secrets:
      WAREHOUSE_KEY:
        required: true
    outputs:
      python-version:
        value: ${{ jobs.check.outputs.python-version }}
```

Ana escribió el archivo que llama, `practice/m08/reusable-workflows/start/warehouse.yml`. En la carpeta de la guía:

```bash
python practice/check.py m08/reusable-workflows
```

```text
Checking practice/m08/reusable-workflows/start/warehouse.yml
problem: permission not needed: contents: write
problem: job warehouse: this key does not work together with uses: timeout-minutes
problem: job warehouse: reusable workflow without a full commit SHA: ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: job warehouse: secrets: inherit gives every secret
problem: jobs.warehouse.uses: expected ./.github/workflows/warehouse-check.yml, found ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: jobs.warehouse.with: expected {"python-version": "3.12"}, found (nothing)
problem: jobs.warehouse.secrets: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found inherit
problem: jobs.report.steps.0.env.VERSION: expected ${{ needs.warehouse.outputs.python-version }}, found (nothing)
Result: 8 problem(s).
```

1. El repositorio también tiene el secreto `OTHER_KEY`. ¿El archivo llamado puede leerlo, aunque no lo declare?
2. Te piden cambiar `warehouse-check.yml` en una rama e iniciar este archivo desde ella. ¿Qué versión se ejecuta?
3. `PYTHON_VERSION: "3.12"` está en el `env` de quien llama. ¿Qué dice el resumen si el archivo llamado usó otra versión?

Repara el archivo y compara con la [respuesta](../answers/README.es.md#workflows-reutilizables).

## Resumen

Usa una action compuesta para pasos repetidos y un workflow reutilizable para un job repetido. Pasa valores por `with` y cada secreto por nombre, da pocos permisos y toma el archivo del mismo commit o de un SHA completo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Actions compuestas](../composite-actions/README.es.md) · [Siguiente: Uso y coste](../usage-and-cost/README.es.md)
