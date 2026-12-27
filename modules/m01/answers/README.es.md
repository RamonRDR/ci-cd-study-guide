# M01: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Anatomía de un workflow

1. Siempre. Son pasos del mismo job.
2. A veces. Los dos jobs empiezan juntos, y nada decide cuál es más rápido.
3. Nunca. `three` necesita a `one`, y B es parte de `one`.
4. A veces. Es raro, porque D espera a un job entero, pero `two` puede tardar en recibir una máquina. Nunca dependas de eso.
5. Siempre, si hay una máquina disponible. `two` no sabe que `one` existe.
6. Nunca. B no se ejecuta, `one` falla y `three` se omite.

Una ejecución con act dio el orden A, C, B, D. La tuya puede ser distinta en la posición de C. Cuando termines, borra `order.yml`: se ejecutaría con cada push.

[Volver a la lección](../anatomy-of-a-workflow/README.es.md)

## Eventos y filtros

1. `branches: [master]`. El repositorio no tiene una rama con ese nombre, así que el filtro de `push` nunca coincide.
2. `paths` tiene solo `app/**`. Añade `tests/**` y la ruta del archivo de workflow.
3. `types: [opened]`. Reemplaza la lista por defecto, así que `synchronize` desapareció. Quita la línea, y vuelve el valor por defecto.

actionlint conoce el lenguaje del archivo, y cada una de esas líneas es válida. No conoce el nombre de tu rama, tus carpetas ni tu intención. El archivo reparado está [aquí](../../../practice/m01/events-and-filters/answer/tests.yml). Fíjate en que `pull_request` no tiene `paths`: todo pull request se prueba, y el filtro solo ahorra tiempo en `main`.

[Volver a la lección](../events-and-filters/README.es.md)

## Jobs y runners

Primera parte. Esta es la salida de una ejecución con act, abreviada:

```text
[Two machines/write]   | 10 units
[Two machines/write]   | NOTE is:
[Two machines/write]   Job succeeded
[Two machines/read ]   | cat: report.txt: No such file or directory
[Two machines/read ]   Job failed
```

El archivo queda en el disco de la primera máquina, así que el segundo paso lo lee. La variable murió con el shell del primer paso. El job `read` tiene otra máquina, donde el archivo nunca existió; `needs` da el orden, no los archivos.

La reparación más simple es mover el paso "Look from another job" al final de `write` y borrar `read`. Si el trabajo depende de los mismos archivos, en general es un solo job. Los artefactos pueden llevar un archivo entre jobs, y un módulo posterior los usa.

Segunda parte:

1. `ubuntu-latest`. La versión que importa está fijada, y la imagen sigue con soporte sin trabajo.
2. `ubuntu-24.04`, con una nota del motivo y un plan para dejarla, porque esa imagen también se retirará.
3. `windows-latest`. Solo Windows puede demostrarlo. Mantén las otras comprobaciones en Ubuntu.

[Volver a la lección](../jobs-and-runners/README.es.md)

## Steps y shells

Ambos jobs quedan verdes, y ambos están mal:

- **Ubuntu:** las pruebas van antes de `| tee result.txt`. `tee` copia el texto a la pantalla y a un archivo, y termina con cero. Sin `pipefail`, solo cuenta `tee`.
- **Windows:** `shell: cmd` no se detiene en una línea que falla. El comando de la versión va al final y funciona, así que el paso termina con cero. Quitar solo `cmd` daría PowerShell, con el mismo resultado.

El bloque en `defaults` repara Ubuntu. El paso de Windows tiene su propio `shell`, y gana el valor más específico, así que también debes quitar esa línea. Entonces ambos jobs usan Bash con `pipefail`. El archivo reparado está [aquí](../../../practice/m01/steps-and-shells/answer/shells.yml).

El job de Ubuntu de la respuesta se ejecutó con act y quedó verde con las pruebas correctas. El job de Windows solo se leyó, porque act no tiene una máquina Windows.

[Volver a la lección](../steps-and-shells/README.es.md)

## Usar actions

1. La que tenga la imagen. La entrada está escrita `python_version`, con guion bajo, así que la action no recibe ninguna versión. En una ejecución con act, dijo:

```text
The `python-version` input is not set.  The version of Python currently in `PATH` will be used.
```

El paso quedó verde de todos modos. En la imagen de diciembre de 2026, eso sería Python 3.14, no 3.12. actionlint tampoco encuentra este error, porque no conoce las entradas de una action fijada por SHA.

2. El valor por defecto de `persist-credentials` es `true`: deja la clave configurada para los comandos Git de los siguientes pasos. Este job solo lee el código una vez, así que no lo necesita.

3. No. Es una línea, funciona en tu equipo, y una action solo añadiría código en el que confiar.

El archivo reparado está [aquí](../../../practice/m01/using-actions/answer/tests.yml). El tercer problema del verificador es la entrada mal escrita: cambia el guion bajo por un guion.

[Volver a la lección](../using-actions/README.es.md)

## Ejecuciones manuales y programadas

El archivo inicial se ejecuta todos los días a las 03:17 UTC, que son las 00:17 en Brasilia. El comentario del archivo dice otra cosa, y nadie comprueba los comentarios. Las cinco reparaciones:

- `cron: "17 6 * * 1"`: suma tres horas para llegar a UTC, y 1 en el último campo es lunes.
- `type: choice` con `options`. Como texto libre, alguien podría escribir `3,12` y descubrirlo solo en una ejecución roja. Las versiones necesitan comillas.
- `inputs.python || '3.12'`: sin eso, la ejecución programada da una versión vacía, y las pruebas usan el Python de la imagen.
- `REASON` en `env`, con `scheduled run` como valor cuando no hay entrada.
- `echo "Reason: $REASON"`: el texto de una persona llega como dato. Escrito directamente dentro de `run`, se volvería parte del script.

El archivo reparado está [aquí](../../../practice/m01/manual-and-scheduled-runs/answer/python-check.yml). Con act, mostró `Reason: scheduled run` para la programación. Solo se probó la versión 3.12.

[Volver a la lección](../manual-and-scheduled-runs/README.es.md)

## Resúmenes y anotaciones

1 y 2. El paso queda verde y el título se pierde. Esta es la salida real:

```text
::error::Wrong version
0
stockline 0.1.0
```

3. Los tres errores:

- El segundo `>` borró el título. Usa `>>` en todas las líneas.
- `::error` no hace fallar el paso. Añade `exit 1`.
- La anotación no tiene archivo, línea ni el valor encontrado.

```yaml
      - name: Check the version
        run: |
          version=$(python -m app.server --version)
          echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
          echo "Found: $version" >> "$GITHUB_STEP_SUMMARY"
          if [ "$version" != "stockline 9.9.9" ]; then
            echo "::error file=app/__init__.py,line=2,title=Wrong version::Expected stockline 9.9.9, found $version"
            exit 1
          fi
```

Ahora los mismos tres comandos muestran:

```text
::error file=app/__init__.py,line=2,title=Wrong version::Expected stockline 9.9.9, found stockline 0.1.0
1
### Stockline
Found: stockline 0.1.0
```

[Volver a la lección](../summaries-and-annotations/README.es.md)

## Revisar un workflow

1 y 3. Los hallazgos, en el orden de la tabla:

- **Evento:** no hay `pull_request`, y `push` no tiene rama. Un pull request desde un fork no se probaría antes del merge.
- **Permisos:** `write-all` da todos los permisos a un job que solo lee.
- **Versiones:** `checkout@main` ejecuta lo que haya en esa rama hoy. `3.x` significa cualquier Python 3. `ubuntu-22.04` pierde el soporte [el 17 de abril de 2027](https://github.com/actions/runner-images/issues/14254).
- **Límite de tiempo:** ningún job tiene uno.
- **Resultado:** la tubería oculta una prueba que falla, y el job `report` busca un archivo que quedó en otra máquina.

Los dos errores del resultado son fáciles de ver en una ejecución. Una copia del archivo, solo con las versiones corregidas, se ejecutó con act en un Stockline con un error plantado. La salida está abreviada:

```text
[Stockline checks/test]   | FAILED (failures=1)
[Stockline checks/test]   Job succeeded
[Stockline checks/report]   | tail: cannot open 'result.txt' for reading: No such file or directory
[Stockline checks/report]   Job failed
```

El job con la prueba rota queda verde, y el que queda rojo da un motivo que no tiene nada que ver. Con el archivo reparado y el mismo error plantado, el job `test` falló, como debía.

2. Una buena elección es `write-all` con `checkout@main`, la falta de `pull_request` y el fallo oculto. Por ejemplo: "En el paso `Run the tests`, el resultado de las pruebas se pierde en la tubería, así que una prueba que falla da un check verde. Añade `shell: bash` al paso. Esto debería cambiar antes del merge." La imagen antigua puede ser una sugerencia.

4. El comentario junto a `setup-python` dice `v6.0.0`, pero ese commit es la versión 7.1.0, como viste en [Usar actions](../using-actions/README.es.md). El código que se ejecuta está bien; la información para las personas es falsa.

5. El archivo reparado está [aquí](../../../practice/m01/reviewing-a-workflow/answer/checks.yml). El job `report` desapareció, y su paso pasó al final de `test`. Cuando una prueba falla, ese último paso no se ejecuta; el próximo módulo muestra cómo mantenerlo. Superar el verificador no demuestra que un workflow sea seguro.

[Volver a la lección](../reviewing-a-workflow/README.es.md)
