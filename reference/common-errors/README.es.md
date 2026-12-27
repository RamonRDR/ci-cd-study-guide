# Errores comunes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Mensajes que vas a encontrar, qué los causa y qué escribir en su lugar.

## Invalid workflow file

GitHub no pudo leer el archivo, así que ningún job empezó. La causa habitual es la indentación, un tabulador o una clave en el nivel equivocado.

**Sintaxis**

```text
Invalid workflow file: .github/workflows/FILE.yml
```

**Ejemplo**

```bash
actionlint .github/workflows/tests.yml
```

**Cuidado:** Mientras el archivo sea inválido, cada commit nuevo da una ejecución fallida. Revisa el archivo en tu máquina antes de hacer el push.

**Aprende:** [Comprobar workflows localmente](../../modules/m00/checking-workflows-locally/README.es.md) · [Documentación](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs)

## Resource not accessible by integration

El token del job no tiene un permiso que el comando necesita. "Integration" es el token.

**Sintaxis**

```text
Resource not accessible by integration (HTTP 403)
```

**Ejemplo**

```yaml
permissions:
  issues: write
```

**Cuidado:** El mensaje no dice qué permiso falta; la página de la operación de la API sí. Agrega ese, en ese job, y nunca `write-all`.

**Aprende:** [Permisos del token](../../modules/m04/token-permissions/README.es.md) · [Documentación](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api#resource-not-accessible)

## Start directory is not importable

Python no encontró la carpeta de las pruebas. En un job, el paso que trae el código normalmente falta o viene después.

**Sintaxis**

```text
ImportError: Start directory is not importable: 'FOLDER'
```

**Ejemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m unittest discover -s tests
```

**Cuidado:** Si el código está ahí, mira el nombre en el comando: `test` y `tests` son carpetas diferentes.

**Aprende:** [Tu primer workflow](../../modules/m00/first-workflow/README.es.md) · [Documentación](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## Connection refused

Nada escucha en esa dirección y ese puerto. Con un contenedor de servicio, el puerto no se abrió o el programa aún no está listo.

**Sintaxis**

```text
connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

**Ejemplo**

```yaml
ports:
  - "5432:5432"
options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
```

**Cuidado:** Un `sleep` oculta el problema en un día bueno y falla en uno lento. Abre el puerto y espera la verificación de salud.

**Aprende:** [Contenedores de servicio](../../modules/m03/service-containers/README.es.md) · [Documentación](https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers#running-jobs-directly-on-the-runner-machine)

## repository name must be lowercase

El nombre de una imagen tiene una letra mayúscula, normalmente del nombre de la cuenta o del repositorio.

**Sintaxis**

```text
invalid reference format: repository name (NAME) must be lowercase
```

**Ejemplo**

```yaml
- name: Choose the name
  id: name
  run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
```

**Cuidado:** `${GITHUB_REPOSITORY,,}` da letras minúsculas, pero solo en Bash. En PowerShell, usa `$env:GITHUB_REPOSITORY.ToLower()`.

**Aprende:** [Publicar en un registry](../../modules/m05/publishing-to-a-registry/README.es.md) · [Documentación](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'

El job pidió su identidad firmada sin el permiso `id-token: write`, así que GitHub no creó esta variable.

**Sintaxis**

```text
KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'
```

**Ejemplo**

```yaml
permissions:
  id-token: write
```

**Cuidado:** Otros lenguajes y actions muestran otras palabras con la misma causa: busca el nombre de la variable. Un pull request de un fork no recibe este permiso.

**Aprende:** [Credenciales temporales](../../modules/m04/short-lived-credentials/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Actions en la línea de comandos](../actions-command-line/README.es.md)
