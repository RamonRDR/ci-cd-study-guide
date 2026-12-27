# Entornos y aprobación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Proteger un entorno con una aprobación y limitar qué rama o etiqueta llega a él

## Prerrequisitos

[Qué cambia un despliegue](../what-a-deployment-changes/README.es.md).

## Conceptos

Hasta ahora, quien integra un cambio en `main` también decide todo lo que viene después. Para producción quieres una pregunta más, hecha justo antes de que ocurra: ¿esto puede salir ahora? En GitHub, esa pregunta pertenece a un entorno. Es un nombre con reglas, y un job entra en él con la clave `environment`.

El job no empieza antes de que se cumplan todas las reglas. En diciembre de 2026, los repositorios públicos tienen [todas estas](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) en el plan gratuito:

| Regla | Qué hace |
|---|---|
| Required reviewers | Hasta seis personas o equipos en la lista, y basta una aprobación |
| Prevent self-review | Quien inició el despliegue no puede aprobarlo |
| Wait timer | Espera una cantidad de minutos, hasta 30 días |
| Deployment branches and tags | Solo entran los nombres que indiques |

Un entorno también tiene sus propias variables y sus propios secretos. El mismo nombre, por ejemplo `WAREHOUSE`, puede tener un valor en `staging` y otro en `production`, y un secreto llega al job solo después de la aprobación. Un job que nadie aprueba [falla después de 30 días](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments).

## Ejemplos

En Settings, abre Environments y crea dos, `staging` y `production`:

1. En los dos, en "Deployment branches and tags", elige "Selected branches and tags" y añade la rama `main`.
2. En `production`, marca "Required reviewers" y añádete. Aquí trabajas por tu cuenta, así que deja "Prevent self-review" apagado, o nadie podría aprobar. En un equipo, actívalo.
3. En los dos, añade la variable de entorno `WAREHOUSE`, con el valor `test` en uno y `main` en el otro.

Después, lleva `.github/workflows/approval.yml` a `main` por pull request y pulsa "Run workflow":

```yaml
name: Approval
on:
  workflow_dispatch:

permissions: {}

jobs:
  staging:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: staging
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"

  production:
    needs: staging
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"
```

## Resultados esperados

Según la documentación, `staging` se ejecuta enseguida, y `production` muestra "Waiting". Abre la ejecución, pulsa "Review deployments", selecciona el entorno y elige "Approve and deploy" o "Reject". Un rechazo hace fallar la ejecución.

act no conoce los entornos: aquí ejecutó los dos jobs sin preguntar, con un solo valor de `WAREHOUSE` para ambos. Así que las reglas de esta lección se leyeron en la documentación, y solo tú puedes verlas funcionar.

## Errores comunes

Escribir el nombre con un error: GitHub [crea el entorno que falta](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments), sin ninguna regla, y el job se ejecuta. Esperar que un entorno haga que los despliegues se esperen entre sí: eso es trabajo de `concurrency`, y los dos [no están conectados](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments). Aprobar una ejecución antigua que quedó olvidada: producción vuelve a una versión más vieja. Recházala.

## Seguridad

Por defecto, quien administra puede saltarse las reglas. Desactiva "Allow administrators to bypass configured protection rules" en `production`. La aprobación también vale solo lo que la persona lee: antes de pulsar el botón, mira el commit, el resultado de staging y la lista de la lección anterior.

## Actividad guiada

`practice/m07/environments-and-approval/start/approval.yml` se escribió con prisa. En la carpeta de la guía:

```bash
python practice/check.py m07/environments-and-approval
```

```text
Checking practice/m07/environments-and-approval/start/approval.yml
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.production.needs: expected staging, found (nothing)
problem: jobs.production.environment: expected production, found prod
problem: jobs.production.concurrency.cancel-in-progress: expected false, found true
Result: 4 problem(s).
```

1. Con el archivo inicial y tus dos entornos, ¿alguien pide una aprobación? ¿Qué encuentras después en Settings?
2. ¿Qué muestra el job `staging`?
3. Repara el archivo. En tu repositorio, crea una rama `try-approval` desde `main`, haz el push y ejecuta el workflow en ella. Predice antes el resultado.

Borra la rama y compara con la [respuesta](../answers/README.es.md#entornos-y-aprobación).

## Resumen

Un entorno retiene un job hasta que se cumplen sus reglas, y solo entonces le da los secretos. Indica quién aprueba y qué ramas pueden entrar, escribe el nombre exacto y usa `concurrency` para el orden.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué cambia un despliegue](../what-a-deployment-changes/README.es.md) · [Siguiente: Despliegue en staging](../deploying-to-staging/README.es.md)
