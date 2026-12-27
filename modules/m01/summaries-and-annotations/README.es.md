# Resúmenes y anotaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar un resumen corto y anotaciones que muestran la causa de un fallo sin abrir el log

## Prerrequisitos

[Ejecuciones manuales y programadas](../manual-and-scheduled-runs/README.es.md).

## Conceptos

Un log responde "qué ocurrió, línea por línea". Una persona con un pull request rojo tiene una pregunta más corta: ¿qué está mal y dónde? Dos herramientas [responden](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands) sin abrir el log.

- **Resumen:** un texto en Markdown en la página de la ejecución. La variable `GITHUB_STEP_SUMMARY` tiene la ruta de un archivo, y lo que un paso escribe en ese archivo aparece ahí. Usa `>>`, que añade una línea; un solo `>` borra lo que el paso escribió antes.
- **Anotación:** un mensaje unido a un archivo y a una línea. Un paso imprime una línea en un formato especial, y GitHub la muestra en la página de la ejecución y junto a esa línea en el pull request. Hay tres niveles: `error`, `warning` y `notice`.

```text
::error file=app/stock.py,line=6,title=Wrong limit::Use 1_000_000
```

Una anotación es solo un mensaje. Ni siquiera `::error` hace fallar el paso; eso lo hace el código de salida. Escribe el mensaje y después termina con `exit 1`.

## Ejemplos

La primera lección de esta guía tenía un error de escritura, `100_000`, que ninguna prueba notó. Este paso protege esa línea. Va en `tests.yml`, después del checkout:

```yaml
      - name: Check the limit
        run: |
          echo "### Limit of a movement" >> "$GITHUB_STEP_SUMMARY"
          grep "^LIMIT = " app/stock.py >> "$GITHUB_STEP_SUMMARY"
          if ! grep -q "^LIMIT = 1_000_000$" app/stock.py; then
            line=$(grep -n "^LIMIT = " app/stock.py | cut -d: -f1)
            echo "::error file=app/stock.py,line=$line,title=Wrong limit::Use 1_000_000"
            exit 1
          fi
```

`grep` encuentra una línea, y `grep -n` también da su número. El resumen se escribe antes de la comprobación, así que existe aunque el paso falle. En PowerShell, la ruta es `$env:GITHUB_STEP_SUMMARY`:

```powershell
"### Limit of a movement" >> $env:GITHUB_STEP_SUMMARY
```

## Resultados esperados

Con `LIMIT = 100_000` en el código, act mostró la anotación, el paso rojo y el resumen:

```text
::error file=app/stock.py,line=6,title=Wrong limit::Use 1_000_000
Failure - Main Check the limit
Summary - ### Limit of a movement
LIMIT = 100_000
```

Las líneas están abreviadas. La forma en que GitHub las dibuja en la página viene de la documentación, porque act no tiene páginas.

## Errores comunes

Copiar todo el log en el resumen: nadie lo lee, y cada paso tiene un límite de 1 MiB. Crear una anotación para cada detalle: GitHub conserva [10 de cada nivel por paso y 50 por job](https://github.com/actions/toolkit/blob/main/docs/problem-matchers.md#limitations). Olvidar `file` y `line`: el mensaje aparece, pero no lleva al código.

## Seguridad

En un repositorio público, todos pueden leer los resúmenes y las anotaciones, igual que el log. Nunca escribas ahí una contraseña, un token o todo el entorno "para investigar".

## Actividad guiada

Este paso debería publicar la versión y fallar cuando no es 9.9.9, un número inventado. Tiene tres errores:

```yaml
# Bad example: find three errors.
      - name: Check the version
        run: |
          echo "### Stockline" > "$GITHUB_STEP_SUMMARY"
          python -m app.server --version > "$GITHUB_STEP_SUMMARY"
          if python -m app.server --version | grep -q "9.9.9"; then
            echo "Version is right" >> "$GITHUB_STEP_SUMMARY"
          else
            echo "::error::Wrong version"
          fi
```

1. Predice el contenido del resumen y el color del paso.
2. Copia las líneas de `run` a un archivo llamado `check.sh`, en la carpeta `stockline` de la guía, y ejecútalo en Bash (en Windows, en Git Bash). Esta vez la variable es tuya:

```bash
GITHUB_STEP_SUMMARY=summary.md bash -e check.sh
echo $?
cat summary.md
```

3. Repara los tres errores, para que una persona encuentre la línea incorrecta sin el log. La versión está en la línea 3 de `app/__init__.py`. Borra `summary.md` y repite; al final, borra ambos archivos.

Compara con la [respuesta](../answers/README.es.md#resúmenes-y-anotaciones).

## Resumen

El resumen dice qué se encontró, la anotación dice dónde, y el código de salida decide el color. Escribe pocas líneas que una persona pueda usar, y escríbelas antes de que el paso pueda fallar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ejecuciones manuales y programadas](../manual-and-scheduled-runs/README.es.md) · [Siguiente: Revisar un workflow](../reviewing-a-workflow/README.es.md)
