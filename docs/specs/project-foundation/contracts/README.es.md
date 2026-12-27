# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versión 0.1.0. Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías, con 100 registros en total. El número de registros de cada categoría es el `targetEntries` del manifiesto. Cada categoría es un archivo en [`reference`](../../../../reference/README.es.md), y cada registro tiene un título único y estos campos, en este orden: qué hace, sintaxis, ejemplo, cuidado y enlaces a la lección y a la documentación oficial. El código es igual en los tres idiomas. [`tests/test_reference.py`](../../../../tests/test_reference.py) prueba este contrato.

## Stockline

[Stockline](../../../../stockline/app/server.py) 0.2.0 escucha en el puerto 8090 y ofrece `GET /health`, `GET /version`, `GET /stock` y `POST /movements`. Un movimiento tiene un `sku` y un `change` distinto de cero; la cantidad de un `sku` es la suma de sus movimientos. Los movimientos inválidos devuelven 422, una retirada mayor que el inventario 409, las rutas desconocidas 404 y los cuerpos de más de 4096 bytes 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` y `STOCKLINE_DB` configuran el proceso: el último es un archivo SQLite o una dirección `postgresql://`, que necesita los paquetes de `stockline/requirements/postgres.txt`. Además, `--version` muestra la versión y termina. La versión tiene una sola fuente: `app/__init__.py`. `python tools/package.py` escribe `dist/stockline.pyz` y `dist/SHA256SUMS`, con los mismos bytes en cualquier sistema. El `Dockerfile` construye una imagen que se ejecuta sin root, responde a una comprobación de salud y recibe `VERSION` y `REVISION` como labels. `python tools/check_release.py v0.2.0` se detiene cuando la etiqueta, el código y el principio de `CHANGELOG.md` no coinciden. `compose.yaml` ejecuta la imagen de `STOCKLINE_IMAGE` en `127.0.0.1`, con los datos en un volumen. `python tools/check_deployment.py URL VERSION` termina con 1 cuando el servicio no está sano, tiene otra versión o no puede registrar un movimiento. Los próximos sprints amplían este contrato por versión.

## Práctica

Cada ejercicio es una carpeta `practice/mNN/slug-de-la-lección` con `start`, `answer` y `exercise.json`: los disparadores, comandos y permisos que el workflow necesita, los problemas esperados en el inicio y los defectos plantados, cada uno con los problemas exactos que debe causar. También puede dar valores exactos para rutas del archivo (`values`), los sistemas donde se ejecutan los comandos (`systems`), valores para expresiones (`expressions`) y los pasos que solo GitHub puede ejecutar, con el motivo (`notRun`). [`practice/check.py`](../../../../practice/check.py) lee el archivo del estudiante y nunca lo ejecuta. Rechaza texto externo (`github.event.*`, `github.head_ref`, `github.ref_name`, `inputs.*`) y secretos escritos dentro de `run`, y `pull_request_target` o `workflow_run` con el código de un pull request. También lee una action compuesta (`action.yml`) y un job que llama a un workflow reutilizable, que necesita un SHA completo y secretos por nombre. [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) demuestra el verificador en CI y ejecuta los comandos de cada respuesta en una copia de Stockline. [`scripts/external_checkers.py`](../../../../scripts/external_checkers.py) añade actionlint 1.7.12 y zizmor 1.33.1. [`scripts/postgres_smoke.py`](../../../../scripts/postgres_smoke.py) ejecuta las pruebas de Stockline con PostgreSQL en un contenedor desechable, en Linux. [`scripts/image_smoke.py`](../../../../scripts/image_smoke.py) construye la imagen y prueba un contenedor, en Linux. [`scripts/deployment_smoke.py`](../../../../scripts/deployment_smoke.py) despliega, encuentra una versión mala y vuelve atrás con Compose, en Linux. `also` comprueba más archivos del mismo ejercicio, cada uno con lo que se espera de él, y `kind: data` lee un archivo YAML que no es un workflow, como `dependabot.yml`. Un defecto puede indicar otro `file`. Con `--answer`, el verificador lee la respuesta publicada.

## Proyectos y evaluaciones

Cada proyecto es una carpeta de `projects` con su enunciado, su `solution` y un ejercicio en `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) comprueba las secciones y que el código de la página sea igual a los archivos.

Los archivos de [`assessments`](../../../../assessments/quizzes.json) son la fuente de `quizzes`, `challenges` e `interviews`. Nadie edita esas páginas a mano: `python -m scripts.assessments --write` las crea, el CI rechaza una página diferente, y `--run` demuestra los quizzes que tienen una comprobación. Cada registro tiene un ID que no cambia y al menos una lección.

## Learning Hub

Un sitio usa un único commit aprobado, con un lock que guarda él mismo. El [contrato](../../../../integration/contract.json) lista los archivos de datos y las rutas congeladas, la [página de entrega](../../../learning-hub/handoff.es.md) tiene las reglas, y el [consumidor de referencia](../../../../scripts/consumer.py) las aplica. La CI comprueba que rechaza cada caso inválido.
