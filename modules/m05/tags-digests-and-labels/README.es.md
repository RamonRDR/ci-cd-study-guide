# Etiquetas, digests y labels

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Rastrear una imagen hasta su commit y referirse a ella por su digest

## Prerrequisitos

[Publicar en un registry](../publishing-to-a-registry/README.es.md). Para la actividad, Docker en tu equipo; sin él, puedes responder leyendo.

## Conceptos

Un usuario informa de un error en producción. La primera pregunta es qué código se está ejecutando allí. Tres nombres de una imagen ayudan, y cada uno promete algo distinto:

| | Ejemplo | ¿Puede cambiar? | Sirve para |
|---|---|---|---|
| Etiqueta | `:main`, `:0.2.0` | Sí, un push la mueve a otra imagen | Encontrar una imagen con facilidad |
| Digest | `@sha256:...` | No, se calcula a partir del contenido | Decir exactamente qué imagen ejecutar |
| Label | `org.opencontainers.image.revision` | No, está dentro de la imagen | Volver de la imagen al commit |

Incluso una etiqueta que parece fija, como `0.2.0` o un commit, es solo un nombre. Alguien puede enviar otra imagen con ella. Por eso las personas leen la etiqueta, y las máquinas reciben el digest: el despliegue usa `nombre@sha256:...`, y la imagen que arranca es la que se probó.

## Ejemplos

Añade este paso al final del job `publish`, en `image.yml`. Mueve la etiqueta `main` a la imagen nueva, pregunta el digest al registry y lo escribe en el resumen de la ejecución:

```yaml
      - name: Move the tag main and record the digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
```

`${IMAGE%:*}` es el nombre sin la etiqueta. Para volver de una imagen a su commit, lee los labels, con tu cuenta en lugar de `ana`:

```bash
docker pull ghcr.io/ana/stockline-practice:main
docker inspect --format '{{json .Config.Labels}}' ghcr.io/ana/stockline-practice:main
```

Si el paquete es privado, `docker pull` exige iniciar sesión antes. Después pasa el valor de `revision` a `git show`, en tu repositorio de práctica.

## Resultados esperados

Ejecutamos el job con act y el registry en nuestro propio equipo. La etiqueta del commit y la etiqueta `main` recibieron el mismo digest, porque son dos nombres de una sola imagen. Estos son sus labels, en líneas separadas y con el commit abreviado:

```text
"org.opencontainers.image.revision":"b0a4b0f056ec..."
"org.opencontainers.image.source":"https://github.com/Ana/Stockline-Practice"
"org.opencontainers.image.title":"stockline"
"org.opencontainers.image.version":"0.2.0"
```

## Errores comunes

Escribir `latest` en un despliegue: dos equipos que arrancan en días distintos pueden ejecutar imágenes distintas. Repetir una ejecución antigua del workflow: mueve `main` de vuelta a una imagen antigua. Construir otra vez el mismo commit para "recuperar" una imagen: el digest será otro, porque la imagen registra fechas. Guarda la primera.

## Seguridad

Un label es un texto que escribió el autor del build. Cualquiera puede construir una imagen que dice tener tu commit. Te ayuda a investigar tus propias imágenes, y no demuestra nada sobre la imagen de otra persona. La próxima lección añade una prueba.

## Actividad guiada

Usa un registry que existe solo en tu equipo. En `stockline-practice`:

```bash
docker run --detach --name registry-test --publish 127.0.0.1:5001:5000 registry:3@sha256:b16f50434f3fc0f545c4b340b166b0d80f229c027859729bff1407396d006586
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=first .
docker push 127.0.0.1:5001/stockline:main
```

La última línea del push muestra un digest. Cópialo. Después construye y envía otra vez, con `second`:

```bash
docker build --tag 127.0.0.1:5001/stockline:main --build-arg REVISION=second .
docker push 127.0.0.1:5001/stockline:main
```

Antes de ejecutar `docker pull` y `docker inspect` como en el ejemplo, predice:

1. ¿Qué `revision` tiene `127.0.0.1:5001/stockline:main`?
2. ¿`127.0.0.1:5001/stockline@` seguido del primer digest todavía existe? ¿Con qué `revision`?
3. ¿Qué dice el label `version`, y por qué?
4. Producción arrancó con `:main` el lunes, y un segundo equipo arranca con `:main` hoy. ¿Cómo descubrirías que son diferentes?

Termina con `docker rm --force --volumes registry-test` y compara con la [respuesta](../answers/README.es.md#etiquetas-digests-y-labels).

## Resumen

Una etiqueta es un nombre que se mueve, un digest es el contenido, y un label es una nota dentro de la imagen. Publica con una etiqueta, despliega con el digest y usa el label para encontrar el commit.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Publicar en un registry](../publishing-to-a-registry/README.es.md) · [Siguiente: Atestaciones de procedencia](../provenance-attestations/README.es.md)
