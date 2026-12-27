# Entornos y despliegues

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

El entorno de un job y las reglas que deciden quién y qué llega a él.

## environment

Conecta un job con un entorno, como `staging`. El job espera las reglas del entorno, y GitHub registra un despliegue.

**Sintaxis**

```yaml
environment: NAME
```

**Ejemplo**

```yaml
runs-on: ubuntu-latest
timeout-minutes: 10
environment: staging
```

**Cuidado:** Un nombre mal escrito no da error: GitHub crea un entorno nuevo sin ninguna protección. Antes, crea y protege el entorno en Settings.

**Aprende:** [Entornos y aprobación](../../modules/m07/environments-and-approval/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idenvironment)

## environment.url

Registra una dirección junto con el despliegue, para que las personas abran lo que se desplegó.

**Sintaxis**

```yaml
environment:
  name: NAME
  url: ADDRESS
```

**Ejemplo**

```yaml
environment:
  name: staging
  url: ${{ steps.address.outputs.url }}
```

**Cuidado:** La dirección es solo un enlace y no prueba que la versión funcione. Un paso del job debe verificarlo.

**Aprende:** [Despliegue en staging](../../modules/m07/deploying-to-staging/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-environment-name-and-url)

## Required reviewers

Hace que el job espere hasta que una de hasta seis personas o equipos elegidos lo apruebe.

**Sintaxis**

```text
Settings > Environments > NAME > Required reviewers
```

**Ejemplo**

```text
Environment: production
Required reviewers: ana
Prevent self-review: on
```

**Cuidado:** Sin "Prevent self-review", un revisor que inició la ejecución puede aprobarla solo. Un job que nadie aprueba en 30 días falla.

**Aprende:** [Entornos y aprobación](../../modules/m07/environments-and-approval/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#required-reviewers)

## Wait timer

Retiene el job durante un número de minutos antes de que empiece, de 1 a 43.200, que son 30 días.

**Sintaxis**

```text
Settings > Environments > NAME > Wait timer
```

**Ejemplo**

```text
Environment: production
Wait timer: 10 minutes
```

**Cuidado:** Solo da tiempo para que las personas detengan un despliegue. Cuando el tiempo termina, el job sigue, aunque nadie haya mirado.

**Aprende:** [Entornos y aprobación](../../modules/m07/environments-and-approval/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#wait-timer)

## Deployment branches and tags

Limita qué ramas o etiquetas pueden usar el entorno, con un patrón para cada tipo.

**Sintaxis**

```text
Settings > Environments > NAME > Deployment branches and tags
```

**Ejemplo**

```text
Environment: production
Selected branches and tags
  Tag: v*
```

**Cuidado:** Una regla para ramas no cubre las etiquetas, y viceversa. Sin ninguna regla, un job de cualquier rama puede pedir el entorno.

**Aprende:** [Entornos y aprobación](../../modules/m07/environments-and-approval/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#deployment-branches-and-tags)

## Environment secrets

Guarda un secreto que solo reciben los jobs de un entorno, después de que pasan sus reglas.

**Sintaxis**

```bash
gh secret set NAME --env ENVIRONMENT
```

**Ejemplo**

```yaml
environment: production
steps:
  - name: Look for the key
    env:
      WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
    run: test -n "$WAREHOUSE_KEY"
```

**Cuidado:** El job lo lee con el mismo `secrets.NAME`. Si olvida `environment`, recibe el secreto del repositorio con ese nombre o un texto vacío.

**Aprende:** [Entornos y aprobación](../../modules/m07/environments-and-approval/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#environment-secrets)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Artefactos, caché y paquetes](../artifacts-cache-and-packages/README.es.md) · [Siguiente: Actions en la línea de comandos](../actions-command-line/README.es.md)
