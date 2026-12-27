# Concurrencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cancelar ejecuciones reemplazadas de un pull request sin interrumpir un despliegue

## Prerrequisitos

[Timeouts y fallos](../timeouts-and-failures/README.es.md).

## Conceptos

Envías tres commits a un pull request en cinco minutos. Empiezan tres ejecuciones, y solo importa la última. Al mismo tiempo, dos despliegues que se ejecutan juntos pueden dejar el servidor con la mitad de cada versión. La clave `concurrency` resuelve ambos casos: da nombre a un grupo, y solo una ejecución o un job del grupo se ejecuta a la vez.

Lo que ocurre con los demás depende de dos claves. Estas son las reglas de la [página oficial](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency), leída en diciembre de 2026:

| Escribes | El que se está ejecutando | Los que esperan |
|---|---|---|
| Solo `group` | Continúa | Solo el más nuevo espera; el anterior se cancela |
| `cancel-in-progress: true` | Se cancela | El más nuevo empieza |
| `queue: max` | Continúa | Hasta 100 esperan en una cola |

`queue` [llegó en mayo de 2026](https://github.blog/changelog/2026-05-07-github-actions-concurrency-groups-now-allow-larger-queues) y no puede usarse junto con `cancel-in-progress: true`. actionlint 1.7.12 todavía no conoce la clave y la señala como error.

El nombre del grupo decide quién compite con quién. Vale para todo el repositorio, así que dos workflows con el mismo nombre de grupo se estorban. Empiézalo con `github.workflow`.

## Ejemplos

Para un workflow que solo ejecuta pruebas en pull requests, pon este fragmento al nivel de `on` y `jobs`:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

`github.ref` es distinto en cada pull request, así que un commit nuevo cancela solo la ejecución anterior del mismo. Cuando el mismo workflow también se ejecuta en `main`, cancelar deja de ser bueno: cada commit de `main` merece su resultado. Una expresión separa los dos casos:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

Lee `A && B || C` como "si A, entonces B, si no C". `github.run_id` es único, así que cada ejecución en `main` está sola en su grupo. Un despliegue tiene su propio fragmento, dentro del job:

```yaml
concurrency:
  group: stockline-production
  cancel-in-progress: false
```

## Resultados esperados

En GitHub deberías ver la ejecución más antigua del pull request como cancelada, y un segundo despliegue como pendiente mientras el primero se ejecuta. Esta lección no se ejecutó: act no imita los grupos. Las reglas vienen de la documentación, y los fragmentos se comprobaron con actionlint dentro de workflows completos.

## Errores comunes

Un nombre fijo para todo: los pull requests de personas distintas se cancelan entre sí. Usar `github.run_id` en el grupo de un despliegue: cada ejecución tiene su propio grupo, así que nada espera. Esperar que todos los despliegues ocurran: sin `queue: max`, uno más nuevo reemplaza al que estaba esperando. Contar con el orden exacto de la cola: GitHub no lo garantiza.

## Seguridad

Cancela solo lo que puede repetirse sin daño, como las pruebas. Un despliegue, una migración de base de datos o una publicación que se detiene a la mitad puede dejar un estado que nadie planeó. Fíjate en que una regla al nivel del workflow también cancela el job de despliegue que está dentro.

## Actividad guiada

`practice/m02/concurrency/start/delivery.yml` prueba los pull requests y `main`, y tiene un job que hace el papel del despliegue. Su grupo es el texto fijo `stockline`, con `cancel-in-progress: true`. Predice qué ocurre en cada caso:

1. El pull request 7 se está probando, y alguien envía un commit al pull request 8.
2. El despliegue de `main` va por la mitad, y alguien abre un pull request.

```bash
python practice/check.py m02/concurrency
```

```text
Checking practice/m02/concurrency/start/delivery.yml
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found stockline
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found true
problem: jobs.deploy.concurrency.group: expected stockline-production, found (nothing)
problem: jobs.deploy.concurrency.cancel-in-progress: expected false, found (nothing)
Result: 4 problem(s).
```

Repara el archivo. Después predice otra vez, con el archivo reparado: tres commits llegan a `main` con un minuto de diferencia, y cada despliegue tarda diez minutos. ¿Cuántos despliegues se ejecutan? Compara con la [respuesta](../answers/README.es.md#concurrencia).

## Resumen

El grupo dice quién compite, y `cancel-in-progress` dice si se termina el que está en marcha. Cancela las pruebas antiguas del mismo pull request, conserva cada ejecución de `main` y haz que los despliegues esperen en un grupo propio.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Timeouts y fallos](../timeouts-and-failures/README.es.md) · [Siguiente: Funciones de estado y limpieza](../status-functions-and-cleanup/README.es.md)
