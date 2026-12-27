# Desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Repara los archivos de la carpeta `start`, ejecuta el verificador y solo entonces abre la solución. Pasar el verificador no demuestra que un pipeline funciona ni que es seguro.

## 1. La rama de release olvidada

**Junior** · **Dificultad:** básica · 15 minutos

El equipo corrige versiones antiguas de Stockline en ramas como `release/0.2`. La semana pasada, una corrección rompió el programa y nadie recibió un aviso: no apareció ninguna ejecución para el push ni para el pull request. En `main`, ningún push inicia este workflow tampoco. En las ejecuciones de pull requests hacia `main`, el último paso siempre está en rojo.

Al final, un push a `main` o a cualquier rama que empieza con `release/` inicia el workflow, excepto cuando cambia solo archivos Markdown. Un pull request hacia una de esas ramas siempre inicia el workflow, porque su check será obligatorio. El paquete se construye y responde con su versión, y se ejecuta desde la carpeta `dist`. Mantén el orden de las ramas y de los pasos.

**Archivos para reparar:** [`release-branches.yml`](../practice/m11/a-forgotten-release-branch/start/release-branches.yml)

```bash
python practice/check.py m11/a-forgotten-release-branch
```

**Lecciones:** [Eventos y filtros](../modules/m01/events-and-filters/README.es.md), [Steps y shells](../modules/m01/steps-and-shells/README.es.md), [Checks obligatorios](../modules/m03/required-checks/README.es.md)

## 2. Los números que desaparecen

**Junior** · **Dificultad:** básica · 20 minutos

Este workflow debería decir a quien revisa cuántas líneas tiene el programa, y avisar cuando pasa de 150. Stockline tiene 165 líneas hoy. Cada ejecución queda en verde, el resumen dice `Stockline has  lines, and the limit is 150`, y nunca apareció un aviso.

Al final, una ejecución en un pull request escribe el número real en el resumen y muestra el aviso. El límite está escrito en un solo lugar del job y todos los pasos pueden leerlo. Los pasos mantienen su orden, y el segundo entrega dos outputs, `total` y `big`. Los números pasan de un paso a otro como outputs y entran en el script por `env`.

**Archivos para reparar:** [`size.yml`](../practice/m11/numbers-that-disappear/start/size.yml)

```bash
python practice/check.py m11/numbers-that-disappear
```

**Lecciones:** [Variables y contextos](../modules/m02/variables-and-contexts/README.es.md), [Outputs de steps y jobs](../modules/m02/step-and-job-outputs/README.es.md), [Expresiones y condiciones](../modules/m02/expressions-and-conditions/README.es.md)

## 3. Jobs fuera de orden

**Junior** · **Dificultad:** intermedia · 20 minutos

Después de cada merge, este workflow prepara una candidata para la próxima release. Ayer una prueba falló en `main`. El job `package` quedó en verde, y el job `warn`, que existe para días así, no se ejecutó. Alguien también cambió un nombre en el job `version`, y la comparación de la versión nunca se quejó.

Al final, `package` empieza solo después de que `version` y `test` pasaron, y rechaza un paquete cuya respuesta no es exactamente `stockline` y la versión del código. El job `warn` se ejecuta solo cuando algo falló, sea cual sea el job, y escribe el resultado de los tres jobs en el resumen. En una ejecución en verde, no se ejecuta. Escribe las listas de jobs en el orden del archivo.

**Archivos para reparar:** [`candidate.yml`](../practice/m11/jobs-out-of-order/start/candidate.yml)

```bash
python practice/check.py m11/jobs-out-of-order
```

**Lecciones:** [Dependencias entre jobs](../modules/m02/job-dependencies/README.es.md), [Funciones de estado y limpieza](../modules/m02/status-functions-and-cleanup/README.es.md), [Outputs de steps y jobs](../modules/m02/step-and-job-outputs/README.es.md)

## 4. Cobertura en el orden equivocado

**Junior** · **Dificultad:** básica · 20 minutos

Una persona del equipo escribió un workflow nuevo para la cobertura de Stockline. En su equipo dice 98%, y el equipo sabe que el número real está cerca de 86%. En GitHub falla con `No module named coverage`, aunque el paso que instala el paquete está en verde.

Al final, el porcentaje habla del programa en `app`. El job usa Python 3.12 y los mismos paquetes, con hashes registrados, que los otros workflows. Cuando la cobertura está por debajo de 80%, el job queda en rojo y la tabla sigue en el resumen, porque ese es el día en que la gente la necesita. Usa seis pasos, y ningún `if`.

**Archivos para reparar:** [`coverage.yml`](../practice/m11/coverage-in-the-wrong-order/start/coverage.yml)

```bash
python practice/check.py m11/coverage-in-the-wrong-order
```

**Lecciones:** [Cobertura e informes](../modules/m03/coverage-and-reports/README.es.md), [Instalar dependencias](../modules/m03/installing-dependencies/README.es.md), [Usar actions](../modules/m01/using-actions/README.es.md)

## 5. Un nombre para tres artefactos

**Mid-level** · **Dificultad:** intermedia · 25 minutos

El equipo quiere una tabla con el resultado de las pruebas en tres versiones de Python. Con este archivo, un job de la matriz envía su artefacto y los otros dos quedan en rojo en el envío, con pruebas que pasaron. Cuando una prueba falla de verdad en una versión, las otras versiones se cancelan y no hay tabla.

Al final, cada versión se ejecuta hasta el final y envía su propio texto, llamado `result-` más la versión, también cuando sus pruebas fallan. Dentro, el archivo se llama `python-` más la versión, con la extensión `.txt`. El job `table` trae todos a la carpeta `results`, sin una carpeta para cada uno, y muestra una línea por versión aunque una de ellas haya fallado. Nada se ejecuta después de una cancelación. Una prueba fallida todavía deja la ejecución en rojo.

**Archivos para reparar:** [`versions.yml`](../practice/m11/one-name-for-three-artifacts/start/versions.yml)

```bash
python practice/check.py m11/one-name-for-three-artifacts
```

**Lecciones:** [Matriz de ejecuciones](../modules/m02/matrix-builds/README.es.md), [Compartir artefactos entre jobs](../modules/m05/sharing-artifacts/README.es.md), [Funciones de estado y limpieza](../modules/m02/status-functions-and-cleanup/README.es.md)

## 6. La caché que nunca está lista

**Mid-level** · **Dificultad:** intermedia · 30 minutos

Este job debería descargar los paquetes de `requirements/postgres.txt` una vez, guardarlos en una caché e instalarlos sin la red. La primera ejecución en una rama nueva falla con `No matching distribution found for psycopg`. Alguien del equipo la ejecutó de nuevo varias veces, en varios commits, y la caché nunca se encontró.

Al final, la caché guarda la carpeta `wheels`, y su clave tiene el sistema, la versión de Python y el contenido de la lista. La descarga se ejecuta siempre que no se encontró la lista exacta. La instalación usa solo la carpeta y acepta solo archivos con hashes registrados, vengan de donde vengan. Los nombres de los pasos, y el `id` `wheels`, se quedan.

**Archivos para reparar:** [`wheels.yml`](../practice/m11/a-cache-that-is-never-ready/start/wheels.yml)

```bash
python practice/check.py m11/a-cache-that-is-never-ready
```

**Lecciones:** [Caché de dependencias](../modules/m03/caching-dependencies/README.es.md), [Instalar dependencias](../modules/m03/installing-dependencies/README.es.md), [Expresiones y condiciones](../modules/m02/expressions-and-conditions/README.es.md)

## 7. Actualizaciones que nadie lee

**Mid-level** · **Dificultad:** intermedia · 20 minutos

Este es el `dependabot.yml` del repositorio de práctica, donde las listas de paquetes están en la carpeta `requirements` y el `Dockerfile` está en la raíz. Cada mañana llegan pull requests nuevos de actions, uno para cada una, y la gente los cierra sin leer. En seis meses no hubo ningún pull request de un paquete de Python ni de la imagen base.

Al final, Dependabot mira tres cosas, en este orden: las actions, los paquetes de Python y la imagen del `Dockerfile`. Mira los lunes, y cada versión nueva espera 7 días. Todas las actions llegan juntas, en el grupo `actions`. `ruff` y `coverage` llegan juntos, en el grupo `tools`, y el driver de la base de datos llega solo. Como máximo dos pull requests de paquetes están abiertos al mismo tiempo.

**Archivos para reparar:** [`dependabot.yml`](../practice/m11/updates-nobody-reads/start/dependabot.yml)

```bash
python practice/check.py m11/updates-nobody-reads
```

**Lecciones:** [Actualizar dependencias](../modules/m04/updating-dependencies/README.es.md), [Fijar actions](../modules/m04/pinning-actions/README.es.md)

## 8. Una action y quien la usa

**Mid-level** · **Dificultad:** intermedia · 30 minutos

Dos jobs preparan Python de la misma manera, así que alguien pasó los pasos a una action compuesta, en `.github/actions/packages/action.yml`. Ahora los dos jobs están en rojo, y cada uno da un mensaje diferente. Uno de ellos muestra `There is no list '' in the folder requirements` en una anotación, y después continúa.

Al final, la action recibe el nombre de una lista, `dev` o `postgres`, se detiene con código 1 cuando ese archivo no existe, prepara Python 3.12 con una caché que pertenece a esa lista e instala los paquetes. Tiene tres pasos, y sus scripts leen el nombre de la variable `LIST`. El job `lint` la usa con `dev`, y `driver` con `postgres`. Cambia los dos archivos.

**Archivos para reparar:** [`action.yml`](../practice/m11/an-action-and-its-caller/start/action.yml), [`quality.yml`](../practice/m11/an-action-and-its-caller/start/quality.yml)

```bash
python practice/check.py m11/an-action-and-its-caller
```

**Lecciones:** [Actions compuestas](../modules/m08/composite-actions/README.es.md), [Caché de dependencias](../modules/m03/caching-dependencies/README.es.md), [Usar actions](../modules/m01/using-actions/README.es.md)

## 9. Los dos lados de una llamada

**Senior** · **Dificultad:** avanzada · 40 minutos

Las pruebas con PostgreSQL pasaron a un workflow reutilizable, `database-check.yml`, y `candidate.yml` lo llama para dos versiones de Python antes de una release. GitHub rechaza la pareja antes de que empiece cualquier job. Después de corregir el primer mensaje aparece otro, y alguien del equipo empezó a agregar permisos en quien llama.

Al final, quien llama mantiene los permisos que tiene, envía cada versión de la matriz en la entrada `python-version` y escribe en el resumen qué servidor se probó. El archivo llamado declara el tipo de su entrada, la usa, espera a que la base de datos responda antes del primer paso y devuelve un output, `server`. Usa las opciones de salud que ya tienes en `tests.yml`, en el job de PostgreSQL. Nada depende de una variable de quien llama.

**Archivos para reparar:** [`database-check.yml`](../practice/m11/both-sides-of-a-call/start/database-check.yml), [`candidate.yml`](../practice/m11/both-sides-of-a-call/start/candidate.yml)

```bash
python practice/check.py m11/both-sides-of-a-call
```

**Lecciones:** [Workflows reutilizables](../modules/m08/reusable-workflows/README.es.md), [Contenedores de servicio](../modules/m03/service-containers/README.es.md), [Permisos del token](../modules/m04/token-permissions/README.es.md)

## 10. Una etiqueta para la corrección más nueva

**Senior** · **Dificultad:** avanzada · 35 minutos

Algunas personas siguen la etiqueta de imagen `0.2`, que debería ser siempre la corrección más nueva de esa versión. Cuando alguien publica el borrador de v0.2.1 en la página de releases, este workflow debería mover la etiqueta. Nunca se inició. Alguien del equipo lo probó con otro evento, y la imagen llamada `0.2` tenía un digest que nadie había probado. El archivo también es vulnerable: no lo copies a un repositorio antes de corregirlo.

Al final, el workflow se inicia cuando se publica una release. Cada imagen de `main` ya está en el registry con su commit como etiqueta, y `0.2` pasa a ser un nombre más de esa misma imagen, sin construir nada de nuevo. Una prerelease no la mueve. Solo el job `tag` puede escribir paquetes, no descarga el código, y su primer paso es el login. Un cambio que ya empezó no se cancela.

**Archivos para reparar:** [`short-tag.yml`](../practice/m11/a-tag-for-the-newest-correction/start/short-tag.yml)

```bash
python practice/check.py m11/a-tag-for-the-newest-correction
```

**Lecciones:** [Etiquetas, digests y labels](../modules/m05/tags-digests-and-labels/README.es.md), [Una release desde una etiqueta](../modules/m06/release-from-a-tag/README.es.md), [Inyección de script](../modules/m04/script-injection/README.es.md), [Permisos del token](../modules/m04/token-permissions/README.es.md)

## 11. Un sitio a la vez

**Senior** · **Dificultad:** avanzada · 40 minutos

Stockline se ejecuta en dos almacenes, norte y sur. Este workflow despliega en los dos. El mes pasado los dos se detuvieron juntos por culpa de una imagen mala. Otro día, el sur empezó mientras el norte estaba a la mitad, y el norte se canceló. Y una vez los dos ejecutaron imágenes diferentes después de la misma ejecución, porque alguien hizo un merge en medio.

Al final, un job `image` hace el login, lee una sola vez el digest de la imagen de este commit, en un paso con el `id` `digest`, y lo entrega en el output `image`. El job `deploy` va al norte y después al sur, y el sur no empieza si el norte falló. Cada sitio tiene su propio entorno y su propio grupo de concurrencia, `stockline-` más su nombre, y ningún despliegue se corta. Después de que la imagen se inicia, la comprobación del proyecto pregunta al servicio por la versión del código. La limpieza es el último paso y siempre ocurre. Escribe `fail-fast` con su valor, aunque sea el predeterminado.

**Archivos para reparar:** [`sites.yml`](../practice/m11/one-site-at-a-time/start/sites.yml)

```bash
python practice/check.py m11/one-site-at-a-time
```

**Lecciones:** [Despliegue en staging](../modules/m07/deploying-to-staging/README.es.md), [Comprobaciones después del despliegue](../modules/m07/checks-after-deployment/README.es.md), [Entornos y aprobación](../modules/m07/environments-and-approval/README.es.md), [Concurrencia](../modules/m02/concurrency/README.es.md)

## 12. Un comentario para un fork

**Senior** · **Dificultad:** avanzada · 45 minutos

El equipo quiere un comentario con el tamaño del programa en cada pull request, también en los que vienen de forks, cuyo token solo lee. Alguien dividió el trabajo en dos: `measure.yml` se ejecuta con el pull request, y `comment.yml` se ejecuta después, con un token que escribe. El segundo archivo es vulnerable, y además nunca se inicia. No lo copies a un repositorio.

Al final, `measure.yml` solo lee y envía un archivo pequeño, `facts/size`, con el número del pull request, dos puntos y la cantidad de líneas. `comment.yml` se inicia después del workflow con el nombre `Measure`, descarga ese archivo de la ejecución que lo llamó y nada más, rechaza un texto que no sea dos números de hasta 9 dígitos con los dos puntos entre ellos, y comenta. Su token tiene solo lo que el job `comment` usa. Su primer paso es la descarga y el segundo es la comprobación, en una línea de Bash.

**Archivos para reparar:** [`measure.yml`](../practice/m11/a-comment-for-a-fork/start/measure.yml), [`comment.yml`](../practice/m11/a-comment-for-a-fork/start/comment.yml)

```bash
python practice/check.py m11/a-comment-for-a-fork
```

**Lecciones:** [Pull requests de forks](../modules/m04/pull-requests-from-forks/README.es.md), [Permisos del token](../modules/m04/token-permissions/README.es.md), [Compartir artefactos entre jobs](../modules/m05/sharing-artifacts/README.es.md), [Qué alcanza un pipeline](../modules/m04/what-a-pipeline-can-reach/README.es.md)

---

[Guía](../docs/localized/README.es.md) · [Respuestas](../challenges/answers/README.es.md)
