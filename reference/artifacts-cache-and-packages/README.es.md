# Artefactos, caché y paquetes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Cómo guardar archivos, probar que no cambiaron y publicar y encontrar una imagen.

## if-no-files-found

Decide qué hace el envío de un artefacto cuando la ruta no tiene ningún archivo: `warn`, `error` o `ignore`.

**Sintaxis**

```yaml
if-no-files-found: error
```

**Ejemplo**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
```

**Cuidado:** El valor predeterminado es `warn`: un build que escribió en otra carpeta deja una ejecución en verde sin ningún paquete.

**Aprende:** [Qué guardar de una ejecución](../../modules/m05/what-to-keep/README.es.md) · [Documentación](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#customization-if-no-files-are-found)

## retention-days

Elige cuántos días conserva GitHub un artefacto. Sin ella, decide la configuración del repositorio, normalmente 90 días.

**Sintaxis**

```yaml
retention-days: NUMBER
```

**Ejemplo**

```yaml
- uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

**Cuidado:** En un repositorio público, 90 días es también el máximo. Lo que los usuarios necesitarán el próximo año va a una release o a un registry.

**Aprende:** [Qué guardar de una ejecución](../../modules/m05/what-to-keep/README.es.md) · [Documentación](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#retention-period)

## cache-dependency-path

Le dice a `actions/setup-python` qué archivo decide la clave de la caché. Cuando el archivo cambia, la clave cambia.

**Sintaxis**

```yaml
cache: pip
cache-dependency-path: FILE
```

**Ejemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/postgres.txt
```

**Cuidado:** Apúntalo a la lista con las versiones exactas, no al archivo corto `.in`. La caché tiene solo descargas: el paso que instala sigue siendo necesario.

**Aprende:** [Caché de dependencias](../../modules/m03/caching-dependencies/README.es.md) · [Documentación](https://github.com/actions/setup-python/blob/v7.1.0/README.md#caching-packages-dependencies)

## sha256sum --check

Compara archivos con los checksums escritos en una lista y falla si uno es diferente.

**Sintaxis**

```bash
sha256sum --check LIST
```

**Ejemplo**

```yaml
- name: Check the files that arrived
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Cuidado:** Sin `--check`, el comando solo imprime un número y siempre queda en verde. La lista encuentra un accidente, no un ataque: quien cambia el archivo también puede cambiar la lista.

**Aprende:** [Compartir artefactos entre jobs](../../modules/m05/sharing-artifacts/README.es.md) · [Documentación](https://docs.github.com/en/actions/tutorials/store-and-share-data#validating-artifacts)

## docker login ghcr.io

Abre el registry de GitHub con el token del job, antes de publicar una imagen.

**Sintaxis**

```bash
echo "$TOKEN" | docker login ghcr.io --username USER --password-stdin
```

**Ejemplo**

```yaml
- name: Log in to the registry
  env:
    TOKEN: ${{ github.token }}
  run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
```

**Cuidado:** No escribas el token en `--password`: aparecería en la lista de procesos. Para publicar, el job necesita `packages: write`.

**Aprende:** [Publicar en un registry](../../modules/m05/publishing-to-a-registry/README.es.md) · [Documentación](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-in-a-github-actions-workflow)

## docker push

Envía una imagen al registry que está escrito en su nombre.

**Sintaxis**

```bash
docker push ghcr.io/OWNER/NAME:TAG
```

**Ejemplo**

```yaml
- name: Publish the tested image
  env:
    IMAGE: ${{ steps.name.outputs.image }}
  run: |
    docker tag stockline:test "$IMAGE"
    docker push "$IMAGE"
```

**Cuidado:** El nombre solo acepta letras minúsculas. Un push con una etiqueta que ya existe mueve la etiqueta a la imagen nueva, sin ninguna advertencia.

**Aprende:** [Publicar en un registry](../../modules/m05/publishing-to-a-registry/README.es.md) · [Documentación](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## @sha256:

Nombra una imagen por su digest, que se calcula a partir del contenido y no puede moverse.

**Sintaxis**

```text
IMAGE:TAG@sha256:DIGEST
```

**Ejemplo**

```yaml
container: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Cuidado:** Cuando los dos están escritos, el digest decide y la etiqueta solo informa. Despliega con el digest: una etiqueta puede apuntar a otra imagen mañana.

**Aprende:** [Etiquetas, digests y labels](../../modules/m05/tags-digests-and-labels/README.es.md) · [Documentación](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pull-by-digest)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Actions comunes](../common-actions/README.es.md) · [Siguiente: Entornos y despliegues](../environments-and-deployments/README.es.md)
