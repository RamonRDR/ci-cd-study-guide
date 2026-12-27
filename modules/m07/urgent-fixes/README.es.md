# Correcciones urgentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Llevar una corrección urgente a producción con rapidez sin omitir las comprobaciones que importan

## Prerrequisitos

[Estrategias de despliegue](../deployment-strategies/README.es.md), con `image.yml` desplegando en `staging` y `production`, y `rollback.yml`.

## Conceptos

Producción tiene un error que perjudica a las personas ahora. Primero pregunta: ¿llegó con el último despliegue? Entonces vuelve atrás y corrige con calma. Una corrección urgente es para cuando volver no ayuda: el error es antiguo, la base de datos ya cambió o la versión anterior tiene un problema peor.

Si `main` está lista para ir a producción, haz la corrección ahí, como siempre. Si tiene trabajo que no está listo, empieza una rama pequeña desde el commit que se ejecuta en producción, por ejemplo `hotfix/0.2.1`. La rama tiene producción y una corrección, y nada más.

La urgencia puede acortar la espera, nunca la prueba:

| Puedes acortar | Nunca omitas |
|---|---|
| El tamaño: una corrección, sin limpieza | Las pruebas |
| La espera de quien revisa: llama a alguien ahora | Una segunda persona que lea el diff, si tienes equipo |
| El wait timer y el día de la semana | Staging con la misma imagen, y la aprobación |
| La explicación larga, que queda para mañana | La comprobación después del despliegue, y el registro |

## Ejemplos

El camino debe existir antes del día malo. En `image.yml`, por pull request:

1. En `on.push`, escribe `branches: [main, "hotfix/*"]`.
2. En el job `image`, después del checkout, ejecuta las pruebas. Hasta ahora solo se ejecutaban en `tests.yml`, y lo que protegía `main` era el ruleset. Esta rama no tiene esa protección.

```yaml
      - name: Run the tests
        run: python3 -W error -m unittest discover -s tests
```

3. El job `publish` acepta los dos tipos de rama:

```yaml
    if: github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/')
```

4. Su último paso se convierte en dos. La etiqueta `main` se mueve solo en `main`, y el digest siempre se registra:

```yaml
      - name: Move the tag main
        if: github.ref == 'refs/heads/main'
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
      - name: Record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

En Settings, añade la rama `hotfix/*` a los entornos `staging` y `production`. El día malo, toma el commit del resumen del último despliegue, en lugar de `COMMIT`:

```bash
git switch -c hotfix/0.2.1 COMMIT
```

Corrige el error con una prueba, sube la versión, escribe la nota y haz el push de la rama. Abre el pull request hacia `main` en el mismo momento: muestra el diff a quien aprueba, ejecuta `result` y trae la corrección de vuelta. Después de ese merge, `main` se despliega en staging y te espera en producción: no lo apruebes antes de que su trabajo sin terminar esté listo. La etiqueta v0.2.1 va en el commit de la corrección.

## Resultados esperados

El nuevo `image.yml` se ejecutó con act en una rama `hotfix/0.2.1`, con el registry en nuestro propio equipo. Se ejecutaron los cuatro jobs. "Move the tag main" se omitió, y staging y producción recibieron el digest del commit nuevo. act no pide aprobación y no conoce las reglas de los entornos, así que esa parte viene de la documentación.

## Errores comunes

Empezar desde un commit más antiguo que tus jobs de despliegue, como la etiqueta v0.2.0: la rama trae su propio `image.yml` antiguo, y no se despliega nada. Poner "una cosita más" en la rama: si algo se rompe, no sabes cuál de las dos fue. Olvidar llevar la corrección a `main`: el próximo despliegue normal trae el error de vuelta. Si el pull request tiene un conflicto, sus checks [no se ejecutan](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) hasta que lo resuelvas.

## Seguridad

Quien quiere pasar código malo usa la palabra "urgente". Por eso el camino rápido tiene la misma aprobación y ningún botón secreto. Si un día de verdad hay que saltarse las reglas, quien administra lo hace a la vista, escribe el motivo, y el equipo lo lee al día siguiente.

## Actividad guiada

Primera parte, solo con Git, en una carpeta nueva y vacía. En Windows, usa Git Bash. `main` tiene una pantalla sin terminar, y producción tiene un error en el límite:

```bash
git init --initial-branch=main urgent
cd urgent
echo "limit = 100" > stock.txt
git add stock.txt
git commit -m "release in production"
git tag production-now
echo "new screen, not finished" > screen.txt
git add screen.txt
git commit -m "start the new screen"
git switch -c hotfix/0.2.1 production-now
echo "limit = 1000" > stock.txt
git commit -am "fix the limit"
```

1. Predice qué archivos existen ahora y la salida de `git diff --stat production-now`. Después mira.
2. ¿Qué límite tiene `main`? ¿Qué pasa en el próximo despliegue normal? Corrígelo con `git switch main` y `git merge --no-edit hotfix/0.2.1`, y mira los archivos otra vez. En tu repositorio real, este paso es el pull request.

Segunda parte. Después de una mala noche, un equipo añadió una opción "hurry", de prisa. En la carpeta de la guía:

```bash
python practice/check.py m07/urgent-fixes
```

```text
Checking practice/m07/urgent-fixes/start/image.yml
problem: on.workflow_dispatch: expected (nothing), found {"inputs": {"hurry": {"description": "Skip what takes time", "type": "boolean"}}}
problem: jobs.image.steps.1.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.publish.if: expected github.ref == 'refs/heads/main' || startsWith(github.ref, 'refs/heads/hotfix/'), found (nothing)
problem: jobs.publish.steps.4.if: expected github.ref == 'refs/heads/main', found (nothing)
problem: jobs.staging.steps.3.if: expected (nothing), found ${{ !inputs.hurry }}
problem: jobs.production.needs: expected ["image", "publish", "staging"], found ["image", "publish"]
problem: jobs.production.environment: expected production, found (nothing)
Result: 7 problem(s).
```

¿Cuáles de los siete ahorran tiempo, y cuánto? ¿Cuál deja que la rama de cualquier persona llegue a producción? Repara el archivo, borra la carpeta `urgent` y compara con la [respuesta](../answers/README.es.md#correcciones-urgentes).

## Resumen

Vuelve atrás si puedes. Si no, parte de lo que se ejecuta en producción, corrige una cosa y usa el mismo camino: pruebas, una imagen, staging, aprobación, comprobación. Después lleva la corrección a `main` el mismo día.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estrategias de despliegue](../deployment-strategies/README.es.md)
