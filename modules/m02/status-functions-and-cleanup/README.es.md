# Funciones de estado y limpieza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Guardar evidencias y limpiar después de un fallo sin ocultar el fallo

## Prerrequisitos

[Concurrencia](../concurrency/README.es.md).

## Conceptos

Cuando un paso falla, los siguientes no se ejecutan. Eso es correcto para un despliegue y malo para dos tipos de paso: el que guarda la evidencia y el que limpia. Son más útiles justo cuando algo se rompió.

El motivo es una regla oculta. Un `if` sin función de estado, o ningún `if`, incluye `success()`. Para cambiar eso, escribe la función que quieres:

| Función | Se ejecuta tras un éxito | Tras un fallo | Tras una cancelación |
|---|---|---|---|
| `success()`, por defecto | Sí | No | No |
| `failure()` | No | Sí | No |
| `${{ !cancelled() }}` | Sí | Sí | No |
| `always()` | Sí | Sí | Sí |

Prefiere `!cancelled()` para informes y evidencias, como [recomienda](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions) GitHub. Deja `always()` para una limpieza corta que debe ocurrir incluso entonces. Después de una cancelación, lo que siga en ejecución se detiene a la fuerza [a los 5 minutos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation).

La máquina desaparece al final del job, con todos los archivos. Para leer un archivo después, envíalo como artefacto, un archivo que se guarda junto a la ejecución en GitHub.

## Ejemplos

El primer paso de este workflow falla a propósito, y los demás preguntan por él de formas distintas:

```yaml
name: Status
on: push

permissions:
  contents: read

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Break on purpose
        id: broken
        run: test -f missing.txt
      - name: A
        run: echo "A, no condition"
      - name: B
        if: steps.broken.outcome == 'failure'
        run: echo "B, only the outcome"
      - name: C
        if: failure() && steps.broken.outcome == 'failure'
        run: echo "C, failure() and the outcome"
      - name: D
        if: ${{ !cancelled() }}
        run: echo "D, not cancelled()"
      - name: E
        if: always()
        run: echo "E, always()"
```

Este fragmento es un paso que guarda un log con `actions/upload-artifact`. Va en la lista `steps`:

```yaml
- name: Keep the log
  if: ${{ !cancelled() }}
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

## Resultados esperados

Con act, tres pasos se ejecutaron después del fallo, y el job terminó como fallido de todos modos:

```text
C, failure() and the outcome
D, not cancelled()
E, always()
```

El paso B es la sorpresa: su pregunta tiene respuesta sí, pero el `success()` oculto dice que no. El fragmento del artefacto solo se comprobó con la documentación de la action, porque act 0.2.99 no acepta el envío de esta versión.

## Errores comunes

Usar `continue-on-error` para que la limpieza pueda ejecutarse: la limpieza se ejecuta, y el fallo desaparece. Escribir `if: !cancelled()` sin las marcas: YAML da otro significado a `!`. Enviar un archivo que nunca se creó: por defecto la action solo avisa; usa `if-no-files-found: error` cuando el archivo debe existir.

## Seguridad

En un repositorio público, otras personas pueden descargar un artefacto. Antes de enviar un log, piensa en lo que el programa escribe en él: direcciones, nombres, tokens. Envía un archivo y no la carpeta entera, y usa un `retention-days` corto.

## Actividad guiada

`practice/m02/status-functions-and-cleanup/start/smoke.yml` inicia la API de Stockline en segundo plano, escribe su log y su número de proceso en archivos y consulta `/health`. Los tres últimos pasos explican un fallo, guardan el log y detienen la API. Supón que la consulta a la API falla. ¿Cuáles de esos tres pasos se ejecutan? Después:

```bash
python practice/check.py m02/status-functions-and-cleanup
```

```text
Checking practice/m02/status-functions-and-cleanup/start/smoke.yml
problem: job smoke, step 7: the command ignores its own failure
problem: missing command: kill "$(cat server.pid)"
problem: jobs.smoke.steps.4.if: expected failure() && steps.health.outcome == 'failure', found steps.health.outcome == 'failure'
problem: jobs.smoke.steps.5.if: expected ${{ !cancelled() }}, found (nothing)
problem: jobs.smoke.steps.6.if: expected always() && steps.start.outcome == 'success', found success()
Result: 5 problem(s).
```

Repara el archivo y explica por qué el último paso también pregunta por `steps.start.outcome`. Compara con la [respuesta](../answers/README.es.md#funciones-de-estado-y-limpieza).

## Resumen

Sin una función de estado, una condición incluye `success()`. Usa `failure()` para explicar, `!cancelled()` para guardar evidencias y `always()` para una limpieza corta. El job sigue rojo, y ahora dice por qué.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Concurrencia](../concurrency/README.es.md)
