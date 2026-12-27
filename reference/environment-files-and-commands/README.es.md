# Archivos de entorno y comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Archivos, variables y líneas especiales que un paso usa para hablar con GitHub.

## GITHUB_OUTPUT

Tiene la ruta del archivo donde un paso escribe sus salidas, un `nombre=valor` por línea.

**Sintaxis**

```bash
echo "NAME=VALUE" >> "$GITHUB_OUTPUT"
```

**Ejemplo**

```yaml
- name: Make the name
  id: make
  run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
```

**Cuidado:** Usa `>>`; un solo `>` borra lo que el paso ya escribió. En PowerShell, la ruta es `$env:GITHUB_OUTPUT`. Nunca pongas una contraseña en una salida.

**Aprende:** [Outputs de steps y jobs](../../modules/m02/step-and-job-outputs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-output-parameter)

## GITHUB_ENV

Tiene la ruta del archivo que define variables de entorno para los pasos siguientes del job.

**Sintaxis**

```bash
echo "NAME=VALUE" >> "$GITHUB_ENV"
```

**Ejemplo**

```yaml
- name: Change the port
  run: echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
```

**Cuidado:** El paso que escribe el valor no lo ve; solo lo ven los siguientes. Nunca escribas texto de afuera en este archivo.

**Aprende:** [Variables y contextos](../../modules/m02/variables-and-contexts/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable)

## GITHUB_STEP_SUMMARY

Tiene la ruta del archivo cuyo Markdown aparece en la página de la ejecución.

**Sintaxis**

```bash
echo "MARKDOWN" >> "$GITHUB_STEP_SUMMARY"
```

**Ejemplo**

```yaml
- name: Show the version
  run: |
    echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
    python3 -m app.server --version >> "$GITHUB_STEP_SUMMARY"
```

**Cuidado:** Escríbelo antes de que el paso pueda fallar. Cada paso tiene un límite de 1 MiB, y todos pueden leer el resumen en un repositorio público.

**Aprende:** [Resúmenes y anotaciones](../../modules/m01/summaries-and-annotations/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary)

## GITHUB_SHA

Tiene el commit completo de la ejecución, por ejemplo para escribirlo en una imagen o en el nombre de un archivo.

**Sintaxis**

```bash
echo "$GITHUB_SHA"
```

**Ejemplo**

```yaml
- name: Build the image
  run: docker build --tag stockline:test --build-arg REVISION="$GITHUB_SHA" .
```

**Cuidado:** En un pull request, es el commit de merge temporal, que no está en tu rama. En PowerShell, escribe `$env:GITHUB_SHA`.

**Aprende:** [Construir la imagen](../../modules/m05/building-the-image/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/variables#default-environment-variables)

## ::error::

Crea una anotación roja, vinculada a un archivo y una línea si los indicas.

**Sintaxis**

```text
::error file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Ejemplo**

```yaml
- name: Look for the changelog
  run: |
    if ! test -f CHANGELOG.md; then
      echo "::error title=No changelog::Create CHANGELOG.md"
      exit 1
    fi
```

**Cuidado:** El mensaje no hace fallar el paso. Imprímelo y luego termina con `exit 1`.

**Aprende:** [Resúmenes y anotaciones](../../modules/m01/summaries-and-annotations/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-error-message)

## ::warning::

Crea una anotación amarilla, para algo que una persona debe ver y que no detiene el pipeline.

**Sintaxis**

```text
::warning file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Ejemplo**

```yaml
- name: Warn
  if: steps.changelog.outcome == 'failure'
  run: echo "::warning::No CHANGELOG.md"
```

**Cuidado:** Una advertencia que aparece en cada ejecución pronto se ignora. Dale una fecha para convertirse en error o quítala.

**Aprende:** [Timeouts y fallos](../../modules/m02/timeouts-and-failures/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-warning-message)

## ::notice::

Crea una anotación que solo informa, como la versión que se probó.

**Sintaxis**

```text
::notice file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Ejemplo**

```yaml
- name: Show the version
  run: echo "::notice title=Tested version::$(python3 -m app.server --version)"
```

**Cuidado:** GitHub conserva 10 anotaciones de cada nivel por paso y 50 por job. Para una lista, usa el resumen.

**Aprende:** [Resúmenes y anotaciones](../../modules/m01/summaries-and-annotations/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-notice-message)

## ACTIONS_STEP_DEBUG

Muestra más detalle en el log de cada paso cuando una variable o un secreto con este nombre es `true`.

**Sintaxis**

```text
ACTIONS_STEP_DEBUG=true
```

**Ejemplo**

```bash
gh variable set ACTIONS_STEP_DEBUG --body true
```

**Cuidado:** Vale para todos los workflows del repositorio hasta que la borres. Para una sola ejecución, usa `gh run rerun RUN_ID --debug`.

**Aprende:** [Leer una ejecución fallida](../../modules/m08/reading-a-failed-run/README.es.md) · [Documentación](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging#enabling-step-debug-logging)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Expresiones y funciones](../expressions-and-functions/README.es.md) · [Siguiente: Permisos](../permissions/README.es.md)
