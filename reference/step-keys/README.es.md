# Claves de step

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Claves de un paso: qué ejecuta, dónde, con qué valores y cuándo.

## steps

Lista los pasos de un job. Se ejecutan de arriba hacia abajo en la misma máquina.

**Sintaxis**

```yaml
steps:
  - uses: ACTION@SHA
  - run: COMMAND
```

**Ejemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m app.server --version
```

**Cuidado:** La máquina empieza sin tu código: un comando antes del checkout no encuentra archivos. Después de una falla, los pasos siguientes normalmente no se ejecutan.

**Aprende:** [Anatomía de un workflow](../../modules/m01/anatomy-of-a-workflow/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idsteps)

## uses

Ejecuta una action, un programa listo que alguien publicó, como un paso.

**Sintaxis**

```yaml
- uses: OWNER/REPOSITORY@SHA
```

**Ejemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
```

**Cuidado:** Una etiqueta como `v7` puede pasar a otro código. Usa el SHA completo del commit, tomado del repositorio de la action, y conserva la versión en un comentario.

**Aprende:** [Usar actions](../../modules/m01/using-actions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses)

## run

Ejecuta uno o más comandos en un shell nuevo. El paso queda en rojo cuando ese shell termina con un código distinto de cero.

**Sintaxis**

```yaml
- run: COMMAND
```

**Ejemplo**

```yaml
- name: Run the tests
  run: python -W error -m unittest discover -s tests
```

**Cuidado:** Una variable del shell o un `cd` de un paso no llega al siguiente. Nunca escribas texto de afuera con `${{ }}` dentro de `run`; pásalo por `env`.

**Aprende:** [Steps y shells](../../modules/m01/steps-and-shells/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsrun)

## with

Da valores a las entradas de una action. Los nombres válidos están en su `action.yml`.

**Sintaxis**

```yaml
- uses: OWNER/REPOSITORY@SHA
  with:
    INPUT: VALUE
```

**Ejemplo**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Cuidado:** Una entrada mal escrita da solo una advertencia, y la action usa su valor predeterminado. Busca la advertencia cuando un valor parezca ignorado.

**Aprende:** [Usar actions](../../modules/m01/using-actions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepswith)

## id

Da un identificador a un paso, para que los pasos siguientes lean sus salidas y su resultado.

**Sintaxis**

```yaml
- id: ID
  run: COMMAND
```

**Ejemplo**

```yaml
- name: Read the version
  id: source
  run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
```

**Cuidado:** `name` no es un identificador. Sin `id`, `steps.source.outputs.version` es un texto vacío, sin error.

**Aprende:** [Outputs de steps y jobs](../../modules/m02/step-and-job-outputs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsid)

## if

Ejecuta un paso, o un job, solo cuando la expresión es verdadera. Si no, se omite, y eso no es una falla.

**Sintaxis**

```yaml
if: EXPRESSION
```

**Ejemplo**

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

**Cuidado:** Pon toda la comparación dentro de la misma expresión. `${{ github.event_name }} == 'push'` es un texto que nunca está vacío, así que siempre es verdadero.

**Aprende:** [Expresiones y condiciones](../../modules/m02/expressions-and-conditions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsif)

## shell

Elige el programa que ejecuta los comandos del paso, como `bash`, `pwsh` o `python`.

**Sintaxis**

```yaml
- shell: SHELL
  run: COMMAND
```

**Ejemplo**

```yaml
- name: Run the tests and keep the result
  shell: bash
  run: python -m unittest discover -s tests 2>&1 | tee result.txt
```

**Cuidado:** El valor predeterminado de Ubuntu no incluye `pipefail`: sin `shell: bash`, una falla antes del `|` se pierde y el paso queda en verde.

**Aprende:** [Steps y shells](../../modules/m01/steps-and-shells/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell)

## working-directory

Elige la carpeta donde se ejecutan los comandos del paso.

**Sintaxis**

```yaml
- working-directory: FOLDER
  run: COMMAND
```

**Ejemplo**

```yaml
- name: Compare the checksum
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Cuidado:** Solo funciona con `run`; una action tiene sus propias entradas para rutas. La ruta empieza en la raíz del workspace, no en la carpeta del paso anterior.

**Aprende:** [Compartir artefactos entre jobs](../../modules/m05/sharing-artifacts/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsworking-directory)

## continue-on-error

Permite que el job siga cuando este paso falla. En un job, permite que la ejecución pase aunque el job falle.

**Sintaxis**

```yaml
continue-on-error: ${{ CONDITION }}
```

**Ejemplo**

```yaml
- name: Look for the changelog
  id: changelog
  continue-on-error: ${{ github.event_name == 'pull_request' }}
  run: test -f CHANGELOG.md
```

**Cuidado:** Un `true` fijo oculta la falla para siempre. Después de una falla permitida, `steps.changelog.outcome` dice `failure`, pero `conclusion` dice `success`.

**Aprende:** [Timeouts y fallos](../../modules/m02/timeouts-and-failures/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepscontinue-on-error)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Claves de workflow y job](../workflow-and-job-keys/README.es.md) · [Siguiente: Contextos](../contexts/README.es.md)
