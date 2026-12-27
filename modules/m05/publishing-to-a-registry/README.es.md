# Publicar en un registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar una imagen en el registry de GitHub con el token del job, solo desde la rama principal o una etiqueta

## Prerrequisitos

[Construir la imagen](../building-the-image/README.es.md), con el workflow `image.yml` en tu repositorio de práctica.

## Conceptos

Un registry es un servidor que guarda imágenes. GitHub tiene uno, `ghcr.io`, y un job puede publicar allí con su propio token, sin ninguna contraseña tuya. Publicar es lo primero de esta guía que pueden recibir personas de fuera del repositorio, así que cada decisión tiene un motivo:

- **Quién:** solo el job que publica tiene `packages: write`. El job que construye ejecuta código de pull requests, así que solo lee.
- **Cuándo:** solo desde `main`. Un pull request construye, prueba y se detiene ahí. Un proyecto que publica por etiqueta usa `startsWith(github.ref, 'refs/tags/v')` en el mismo lugar.
- **Qué:** la imagen que se probó. Viaja como artefacto, igual que el paquete.
- **Nombre:** `ghcr.io/propietario/repositorio`, solo con minúsculas. La cuenta `Ana` tiene que escribir `ana`.
- **Enlace:** el label `org.opencontainers.image.source` tiene la dirección del repositorio, y GitHub lo usa para [conectar las dos páginas](https://docs.github.com/en/packages/learn-github-packages/connecting-a-repository-to-a-package).

## Ejemplos

En `image.yml`, primero añade el label al comando que construye:

```yaml
        run: docker build --tag stockline:test --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
```

Después añade dos pasos al final del job `image`, y el job `publish` después de él:

```yaml
      - name: Save the tested image
        run: docker save --output image.tar stockline:test
      - name: Keep the tested image
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: image
          path: image.tar
          if-no-files-found: error
          retention-days: 1

  publish:
    needs: image
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: write
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose the name
        id: name
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
      - name: Publish the tested image
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker load --input image.tar
          docker tag stockline:test "$IMAGE"
          docker push "$IMAGE"
```

`--password-stdin` recibe el token por un pipe, así que no aparece en la lista de procesos. `${GITHUB_REPOSITORY,,}` es la forma de Bash de escribir en minúsculas. La etiqueta de la imagen es el commit.

## Resultados esperados

En el pull request, `publish` se omite. Después de integrarlo en `main`, el job se ejecuta. No se publicó nada en GitHub para esta lección. Ejecutamos el workflow con act y un registry con inicio de sesión en nuestro propio equipo, con su dirección en lugar de `ghcr.io` y copias en lugar del artefacto. El job `publish` mostró, abreviado:

```text
Login Succeeded
Loaded image: stockline:test
The push refers to repository [127.0.0.1:5005/ana/stockline-practice]
```

En GitHub, abre el paquete desde tu perfil, en la pestaña Packages, y mira su visibilidad. En diciembre de 2026, la documentación tiene dos reglas. Un paquete creado por un workflow [toma la visibilidad del repositorio](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions), y el primer paquete de una cuenta personal [es privado](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility). Así que no lo supongas: míralo. Un paquete que pasa a ser público nunca puede volver a ser privado.

## Errores comunes

"repository name must be lowercase": el nombre tiene una letra mayúscula. Enviar la primera imagen a mano desde tu equipo: el paquete no queda conectado al repositorio, y el token del job [no tiene permiso](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) para enviar la siguiente. Construir otra vez en el job `publish`: la imagen que la gente descarga no es la que probaste.

## Seguridad

`docker login` escribe el token en un archivo del runner, y el propio Docker avisa de ello. El token deja de funcionar cuando termina el job, y la máquina se descarta. Aun así, deja en este job solo los pasos que publican: sin checkout, sin pruebas y sin ninguna action aparte de la descarga. Cualquier código a su lado podría usar el mismo acceso.

## Actividad guiada

El archivo `practice/m05/publishing-to-a-registry/start/image.yml` publica de otra forma. El archivo es vulnerable a propósito: no lo copies a un repositorio antes de corregirlo. En la carpeta de la guía:

```bash
python practice/check.py m05/publishing-to-a-registry
```

```text
Checking practice/m05/publishing-to-a-registry/start/image.yml
problem: job publish, step 2: secret inside the command: secrets.GITHUB_TOKEN
problem: permissions.packages: expected (nothing), found write
problem: jobs.publish.permissions.packages: expected write, found (nothing)
problem: jobs.publish.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.publish.steps.1.run: expected echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin, found docker login ghcr.io --username "$GITHUB_ACTOR" --password "${{ secrets.GITHUB_TOKEN }}"
problem: jobs.publish.steps.2.run: expected echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT", found echo "image=ghcr.io/$GITHUB_REPOSITORY:latest" >> "$GITHUB_OUTPUT"
Result: 6 problem(s).
```

Responde antes de repararlo:

1. ¿Qué job tiene más acceso del que necesita, y de quién es el código que se ejecuta en él?
2. ¿Qué hace este archivo cuando abres un pull request desde una rama del mismo repositorio?
3. El repositorio es `Ana/stockline-practice`. ¿Qué paso queda en rojo? Y si la cuenta fuera `ana`, ¿qué perderías con la etiqueta `latest`?

Repara el archivo y compara con la [respuesta](../answers/README.es.md#publicar-en-un-registry).

## Resumen

Un job prueba y solo lee. Otro, solo en `main`, recibe la imagen probada, inicia sesión con el token del job y la publica con un nombre en minúsculas y el commit como etiqueta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Construir la imagen](../building-the-image/README.es.md) · [Siguiente: Etiquetas, digests y labels](../tags-digests-and-labels/README.es.md)
