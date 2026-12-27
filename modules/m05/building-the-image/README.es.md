# Construir la imagen

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir y probar la imagen de Stockline en el pipeline antes de publicarla

## Prerrequisitos

[Builds reproducibles](../reproducible-builds/README.es.md). Docker es opcional: el job se ejecuta en GitHub, y solo la prueba en tu propio equipo lo necesita.

## Conceptos

El paquete `stockline.pyz` todavía necesita un equipo con Python. Una imagen lleva todo: un Linux pequeño, Python, las bibliotecas y el programa. Un contenedor es una imagen en ejecución. La receta es el archivo `Dockerfile`, que vino con Stockline.

Una imagen construida no es una imagen que funciona. Antes de publicar, el pipeline hace cuatro preguntas:

1. **¿Se construye?** `docker build` termina con código 0.
2. **¿Está sana?** El `Dockerfile` tiene un `HEALTHCHECK`, un comando que Docker repite dentro del contenedor. Pregunta `/health` a la API.
3. **¿Se puede llegar desde fuera?** Una petición del runner pasa por el puerto publicado.
4. **¿Es la versión correcta?** La respuesta de `/version` debe ser la del código.

El `Dockerfile` también recibe dos valores, `VERSION` y `REVISION`, con `--build-arg`, y los escribe en la imagen como labels. Una lección posterior los usa.

## Ejemplos

Crea `.github/workflows/image.yml` en una rama nueva y abre un pull request:

```yaml
name: Image
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the image
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
      - name: Start it
        run: docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:test
      - name: Wait until it is healthy
        run: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Ask for the version
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

`timeout 60` limita la espera: la pregunta se repite cada segundo, y el paso se rinde después de un minuto. La dirección `127.0.0.1` antes del puerto mantiene el contenedor cerrado para otros equipos. El último paso se ejecuta también después de un fallo.

## Resultados esperados

El job se ejecutó con act y un Docker real. Después de las líneas del build:

```text
healthy
{"version": "0.2.0"}
stockline
```

La última línea es el nombre del contenedor que se eliminó. El paso del log no aparece, porque nada falló. La respuesta de salud tardó unos cinco segundos, que es el intervalo entre dos preguntas en el `Dockerfile`.

## Errores comunes

Esperar con `sleep 10`: es demasiado en un día bueno y poco en uno malo. Mostrar la versión sin compararla: una persona tiene que leer el log para ver el error. Olvidar eliminar el contenedor: GitHub descarta la máquina, pero en tu equipo la siguiente ejecución se detiene con "The container name is already in use".

## Seguridad

Nunca pases una contraseña con `--build-arg`: puede quedar en el historial de la imagen, y quien descarga la imagen puede leerla. El archivo `.dockerignore` de Stockline deja todo fuera, excepto el código y la lista de paquetes, así que un `.env` olvidado no entra en la imagen. Este job ejecuta código de un pull request, por eso solo lee y no publica nada.

## Actividad guiada

Primera parte. Alguien cambia `STOCKLINE_HOST=0.0.0.0` por `STOCKLINE_HOST=127.0.0.1` en el `Dockerfile`, porque "es más seguro". Sin ejecutar nada, di qué paso del ejemplo falla y qué pasos posteriores se ejecutan igualmente.

Segunda parte. En la carpeta de la guía:

```bash
python practice/check.py m05/building-the-image
```

```text
Checking practice/m05/building-the-image/start/image.yml
problem: missing command: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" .
problem: missing command: timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
problem: missing command: curl -sS -f http://127.0.0.1:8090/version | grep -F "\"$VERSION\""
problem: jobs.image.steps.7.if: expected always(), found (nothing)
Result: 4 problem(s).
```

El archivo inicial está en verde con el Stockline de hoy. Para cada uno de los cuatro problemas, describe un día en el que causa un daño. Repara el archivo y compara con la [respuesta](../answers/README.es.md#construir-la-imagen).

## Resumen

Construye, espera la salud con un límite, pregunta desde fuera, compara la versión, muestra el log si algo falló y limpia siempre. Solo una imagen que pasó por todo esto merece publicarse.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Builds reproducibles](../reproducible-builds/README.es.md) · [Siguiente: Publicar en un registry](../publishing-to-a-registry/README.es.md)
