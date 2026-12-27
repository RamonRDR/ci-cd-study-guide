# Actions compuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Convertir steps repetidos en una action local con entradas y outputs claros

## Prerrequisitos

[Reejecuciones y checks inestables](../reruns-and-flaky-checks/README.es.md) y [Usar actions](../../m01/using-actions/README.es.md) para las partes de un `action.yml`.

## Conceptos

En `tests.yml`, los jobs `lint` y `postgres` preparan Python y los paquetes con las mismas líneas. Solo cambia el nombre de la lista. Cuando actualizas Python en uno y olvidas el otro, los dos jobs prueban cosas diferentes. Una action compuesta da un nombre a un grupo de pasos, y los jobs la usan como un solo paso.

Es una carpeta con un archivo `action.yml`. Las [reglas](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax) que sorprenden:

- **`shell`** es obligatorio en cada `run`. El `defaults` del workflow no llega aquí.
- **`required: true`** no detiene nada. Sin la entrada, GitHub pasa un texto vacío, así que la action debe comprobarlo.
- **Los outputs** necesitan un `value` que apunta al output de uno de sus pasos.
- **Los permisos, los secretos y el límite de tiempo** son del job. Una action no puede leer `secrets`; el job pasa el valor como entrada.

Con `uses: ./` y una ruta, el runner lee la carpeta del job, así que el checkout va primero. En diciembre de 2026, GitHub también tiene la forma `$/`, que toma la action del commit de la ejecución y [no necesita checkout](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions). GitHub recomienda esa forma. Esta guía usa `./` porque actionlint 1.7.12 y act 0.2.99 rechazan la nueva.

## Ejemplos

En una rama nueva, crea `.github/actions/python-packages/action.yml`:

```yaml
name: Python packages
description: Install Python 3.12 and the exact packages of one list
inputs:
  requirements:
    description: Path of the list, for example requirements/dev.txt
    required: true
outputs:
  python-version:
    description: The version that was installed
    value: ${{ steps.python.outputs.python-version }}
runs:
  using: composite
  steps:
    - name: The list must exist
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: |
        if [ ! -f "$REQUIREMENTS" ]; then
          echo "::error::The input requirements is not a file: '$REQUIREMENTS'"
          exit 1
        fi
    - name: Install Python
      id: python
      uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
      with:
        python-version: "3.12"
        cache: pip
        cache-dependency-path: ${{ inputs.requirements }}
    - name: Install the exact packages
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: python -m pip install --require-hashes -r "$REQUIREMENTS"
```

En el job `lint` de `tests.yml`, después del checkout, estos pasos reemplazan `setup-python` y la instalación:

```yaml
      - uses: ./.github/actions/python-packages
        id: packages
        with:
          requirements: requirements/dev.txt
      - name: Show the version
        env:
          VERSION: ${{ steps.packages.outputs.python-version }}
        run: echo "Python $VERSION"
```

En `postgres`, basta el primer paso, con `requirements/postgres.txt`.

## Resultados esperados

El workflow se ejecutó con act, resumido:

```text
[Tests/lint    ]   | Successfully installed coverage-7.18.0 ruff-0.17.7
[Tests/lint    ]   ✅  Success - Main ./.github/actions/python-packages
[Tests/lint    ]   | Python 3.12.3
[Tests/postgres]   | Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
[Tests/postgres]   | Ran 5 tests in 0.869s
[Tests/result  ] 🏁  Job succeeded
```

Después escribimos `requirement`, sin la `s` final, en el job. actionlint lo encuentra en una action local, y act mostró el mensaje de nuestro primer paso:

```text
::error::The input requirements is not a file: ''
```

## Errores comunes

"Did you forget to run actions/checkout before running your local action?": el paso va antes del checkout. Poner el checkout dentro de la action: con `./`, la action solo existe después de él. Hacer una action de un solo comando: un archivo más que abrir, y no se ahorra nada.

## Seguridad

Una entrada es texto de fuera. Dentro de la action, `${{ inputs.requirements }}` escrito en un `run` se vuelve parte del script, como viste con el título de un pull request. Pásala por `env`. Las actions dentro de tu action también necesitan el SHA completo.

## Actividad guiada

`practice/m08/composite-actions/start/action.yml` construye el paquete de Stockline y debería dar su checksum al job. El archivo es vulnerable a propósito: no lo copies a un repositorio antes de corregirlo. En la carpeta de la guía:

```bash
python practice/check.py m08/composite-actions
```

```text
Checking practice/m08/composite-actions/start/action.yml
problem: action, step 1: action without a full commit SHA: actions/setup-python@v7
problem: action, step 2: a run of an action needs a shell
problem: action, step 3: text from outside inside the command: inputs.python-version
problem: inputs.python-version.default: expected 3.12, found (nothing)
problem: outputs.checksum.value: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: runs.steps.2.env.ASKED: expected ${{ inputs.python-version }}, found (nothing)
Result: 6 problem(s).
```

1. Un job usa esta action sin `with`, y los dos primeros problemas ya están reparados. ¿Qué Python construye el paquete? ¿El paso queda en rojo?
2. El paso `build` escribe el checksum. ¿Qué recibe el job y por qué?
3. ¿Dónde escribirías `permissions` para esta action?

Repara el archivo y compara con la [respuesta](../answers/README.es.md#actions-compuestas).

## Resumen

Una action compuesta agrupa pasos de un job detrás de un nombre. Comprueba sus entradas, pásalas por `env`, escribe un `shell` en cada `run` y da un `value` a cada output. El job conserva la máquina, los permisos y el límite de tiempo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reejecuciones y checks inestables](../reruns-and-flaky-checks/README.es.md) · [Siguiente: Workflows reutilizables](../reusable-workflows/README.es.md)
