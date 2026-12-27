# Permisos del token

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dar a cada job solo los permisos que usa y leer el error de uno que falta

## Prerrequisitos

[Qué alcanza un pipeline](../what-a-pipeline-can-reach/README.es.md).

## Conceptos

Cada job recibe una clave hecha solo para él, el `GITHUB_TOKEN`. Funciona en un repositorio y [caduca cuando termina el job](https://docs.github.com/en/actions/concepts/security/github_token). No la creas ni la guardas. Lo que decides es qué puede hacer, con `permissions`.

Cuatro reglas explican [esta clave](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions):

- **Una lista cierra el resto.** Si escribes un permiso, todos los que no escribiste pasan a `none`.
- **El job reemplaza al workflow.** Una lista dentro de un job no se suma a la general. Ocupa su lugar.
- **`write` incluye `read`.** Nunca necesitas los dos para el mismo nombre.
- **`permissions: {}` no da nada.** Es lo correcto para un job que no lee el repositorio ni habla con GitHub.

## Ejemplos

El equipo quiere una issue cuando fallan las pruebas semanales. El workflow mantiene `contents: read` para todos, y solo el job que abre la issue lo cambia:

```yaml
  report:
    needs: test
    if: ${{ failure() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    # This list replaces the general one: here, only issues.
    permissions:
      issues: write
    steps:
      - name: Open an issue
        env:
          GH_TOKEN: ${{ github.token }}
          RUN: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
        run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "$RUN"
```

`gh` es la línea de comandos de GitHub, ya instalada en el runner. Un comando no recibe el token por sí solo, así que el paso se lo da en `GH_TOKEN`. El [archivo completo](../../../practice/m04/token-permissions/answer/weekly.yml) tiene el job `test`, una programación y un botón.

## Resultados esperados

Con un error plantado en `app/stock.py`, act ejecutó `test`, que falló, y luego `report`. Sin el error, `report` no se ejecutó. act no tiene un token real, así que aquí no se abrió ninguna issue. Cuando falta un permiso, GitHub responde con el código 403 y este texto:

```text
Resource not accessible by integration
```

"Integration" es el token del job. El mensaje significa que el token [no tiene el permiso](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api), y no dice cuál. Lo dice la página de la operación de la API, y también el encabezado `X-Accepted-GitHub-Permissions` de la respuesta. En el log, abre "Set up job" y compara con la lista "GITHUB_TOKEN Permissions".

## Errores comunes

Responder al 403 con `write-all`: añade el único permiso que falta, en el único job que lo necesita. Poner `issues: write` en un job que también hace checkout y olvidar `contents: read`: en un repositorio privado, el checkout deja de funcionar. Dar `contents: write` "para leer mejor": leer solo necesita `read`.

## Seguridad

Una action puede leer el token de su job aunque no se lo pases. Por eso, no pongas una action que apenas conoces en el job que escribe. El job `report` no tiene ninguna action ni código del repositorio, solo un comando.

## Actividad guiada

Primera parte. La lista general de un workflow es `contents: read`. Para cada job, di qué puede hacer su token:

1. No tiene `permissions`.
2. Tiene `permissions` con `packages: write`.
3. Tiene `permissions: {}`.

Segunda parte. El archivo `practice/m04/token-permissions/start/weekly.yml` da muchos permisos y, aun así, no puede abrir la issue. En la carpeta de la guía:

```bash
python practice/check.py m04/token-permissions
```

```text
Checking practice/m04/token-permissions/start/weekly.yml
problem: permission not needed: contents: write
problem: permission not needed: packages: write
problem: permissions: expected {"contents": "read"}, found {"contents": "write", "issues": "write", "packages": "write"}
problem: jobs.report.permissions: expected {"issues": "write"}, found {"contents": "read"}
Result: 4 problem(s).
```

Explica por qué falla y qué job tiene demasiado poder. Después repara el archivo. Compara con la [respuesta](../answers/README.es.md#permisos-del-token).

## Resumen

Empieza con `contents: read` en el workflow y da un permiso de escritura solo dentro del job que lo usa. La lista de un job reemplaza a la general. "Resource not accessible by integration" pide un permiso, no todos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué alcanza un pipeline](../what-a-pipeline-can-reach/README.es.md) · [Siguiente: Secretos](../secrets/README.es.md)
