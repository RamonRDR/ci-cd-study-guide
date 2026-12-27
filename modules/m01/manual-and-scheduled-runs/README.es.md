# Ejecuciones manuales y programadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar un workflow a mano con entradas validadas y programar otro conociendo los límites de la programación

## Prerrequisitos

[Usar actions](../using-actions/README.es.md).

## Conceptos

No toda ejecución responde a un commit. A veces una persona quiere iniciar una ahora, o una comprobación debe repetirse cada semana aunque nadie cambie el código. Dos eventos hacen eso, y ambos necesitan el archivo de workflow en la rama por defecto, normalmente `main`.

`workflow_dispatch` añade el botón "Run workflow" en la pestaña Actions. Puede pedir entradas. Con `type: choice`, la persona elige de una lista en lugar de escribir texto libre, así que un valor incorrecto ni siquiera se ofrece. Usa `type: string` solo para texto de verdad y pásalo a un comando mediante `env`, nunca directamente dentro de `run`.

`schedule` usa cinco campos: minuto, hora, día del mes, mes y día de la semana (0 es domingo). Tiene [límites](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) que sorprenden:

- La hora es UTC, salvo que añadas la clave `timezone` debajo de `cron`.
- No es puntual. En momentos de mucha carga, sobre todo al comienzo de una hora, una ejecución puede retrasarse o no ocurrir. Elige un minuto como 17 o 43.
- El intervalo más corto es de 5 minutos.
- Siempre usa el último commit de la rama por defecto.
- En un repositorio público, se desactiva después de 60 días sin actividad.

## Ejemplos

Guarda este archivo como `.github/workflows/daily.yml` en tu repositorio de práctica y envíalo a `main`:

```yaml
name: Daily tests
on:
  workflow_dispatch:
    inputs:
      detail:
        description: How much to show
        type: choice
        options: [short, full]
        default: short
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        env:
          DETAIL: ${{ inputs.detail || 'short' }}
        run: |
          echo "Detail: $DETAIL"
          if [ "$DETAIL" = "full" ]; then
            python -m unittest discover -s tests -v
          else
            python -m unittest discover -s tests
          fi
```

En la pestaña Actions, elige "Daily tests", después "Run workflow", y selecciona `full`.

## Resultados esperados

act imitó ambos eventos con este archivo. Primero el manual con `full`, después el programado, ambos abreviados:

```text
Detail: full
test_version_and_usage (test_server.CommandLineTests.test_version_and_usage) ... ok
Ran 9 tests in 1.089s
```

```text
Detail: short
Ran 9 tests in 1.055s
```

En una ejecución programada nadie completa las entradas, y `default` no se usa. La parte `|| 'short'` da el valor para ese caso. El botón, el retraso y los 60 días vienen de la documentación; act no puede mostrarlos.

## Errores comunes

Buscar el botón mientras el archivo está solo en una rama: aparece cuando el archivo llega a `main`. Intercambiar los dos primeros campos: `9 43` no es una hora válida, pero `6 17` sí, y significa 17:06. Probar una programación esperando: añade `workflow_dispatch` al mismo archivo e iníciala a mano.

## Seguridad

Cualquier persona con acceso de escritura puede pulsar el botón y elegir la rama, así que una entrada no es una aprobación. Y una programación se ejecuta sin que nadie mire: dale solo los permisos que necesita y no confíes en ella para un trabajo que debe ocurrir a una hora exacta.

## Actividad guiada

El workflow `practice/m01/manual-and-scheduled-runs/start/python-check.yml` prueba Stockline con otra versión de Python. El archivo es vulnerable a propósito: no lo copies a un repositorio antes de corregirlo. El equipo quiere:

1. A mano, una elección entre 3.12, 3.13 y 3.14, y un texto con el motivo.
2. Por sí solo, una vez por semana, el lunes a las 03:17 en Brasilia (UTC-3), sin `timezone`.
3. En la ejecución programada, la versión 3.12 y el motivo `scheduled run`.

Escribe primero en qué días y a qué hora, en Brasilia, se ejecuta el archivo inicial. Después:

```bash
python practice/check.py m01/manual-and-scheduled-runs
```

```text
Checking practice/m01/manual-and-scheduled-runs/start/python-check.yml
problem: job test, step 3: text from outside inside the command: inputs.reason
problem: missing command: echo "Reason: $REASON"
problem: on.workflow_dispatch.inputs.python.type: expected choice, found string
problem: on.workflow_dispatch.inputs.python.options: expected ["3.12", "3.13", "3.14"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 17 3 * * *
problem: jobs.test.steps.1.with.python-version: expected ${{ inputs.python || '3.12' }}, found ${{ inputs.python }}
problem: jobs.test.steps.2.env.REASON: expected ${{ inputs.reason || 'scheduled run' }}, found (nothing)
Result: 7 problem(s).
```

Repáralo. Compara con la [respuesta](../answers/README.es.md#ejecuciones-manuales-y-programadas).

## Resumen

Una ejecución manual pide entradas, y una lista es más segura que el texto libre. Una programación está en UTC, puede retrasarse, usa solo la rama por defecto y no tiene entradas. Pon ambos eventos en un archivo para poder probar la programación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Usar actions](../using-actions/README.es.md) · [Siguiente: Resúmenes y anotaciones](../summaries-and-annotations/README.es.md)
