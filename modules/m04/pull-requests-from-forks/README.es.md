# Pull requests de forks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar una contribución de un fork sin darle secretos ni un token de escritura

## Prerrequisitos

[Inyección de script](../script-injection/README.es.md).

## Conceptos

Un fork es una copia de tu repositorio en la cuenta de otra persona. Esa persona cambia la copia y propone el cambio con un pull request. Quieres probarlo antes de leer cada línea, y las pruebas ejecutan el código de alguien desconocido.

`pull_request` se creó para esto. Cuando el cambio viene de un fork, GitHub da un token que solo lee y [no entrega los secretos](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request). Otros dos eventos son distintos, porque trabajan para el repositorio y no para el cambio:

| Evento | Archivo de workflow usado | Secretos y token de escritura, desde un fork |
|---|---|---|
| `pull_request` | El del cambio propuesto | No |
| `pull_request_target` | El de la rama predeterminada | Posible |
| `workflow_run`, después de otro workflow | El de la rama predeterminada | Posible |

Los dos últimos existen para etiquetar o comentar una contribución. Solo son seguros mientras no ejecuten su código. Si un workflow así descarga el pull request y ejecuta sus pruebas, el código de alguien desconocido se ejecuta con tus secretos.

## Ejemplos

Este es un mal ejemplo, en dos fragmentos de un archivo. El evento es de confianza, y el checkout pide el código del pull request:

```yaml
# Bad example: a trusted event with the code of a stranger.
on:
  pull_request_target:
```

```yaml
      # Bad example, same file: this downloads the proposed change.
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
          ref: ${{ github.event.pull_request.head.sha }}
```

La corrección es más corta. Tu `tests.yml` ya la tiene:

```yaml
on:
  pull_request:

permissions:
  contents: read
```

```yaml
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
```

## Resultados esperados

GitHub cerró varias de estas puertas por defecto, según sus páginas leídas en diciembre de 2026:

- [8 de diciembre de 2025](https://github.blog/changelog/2025-11-07-actions-pull_request_target-and-environment-branch-protections-changes/): `pull_request_target` siempre usa el workflow de la rama predeterminada. Un archivo antiguo y vulnerable, olvidado en otra rama, ya no se ejecuta.
- [18 de junio de 2026](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout): `actions/checkout` versión 7 rechaza el código de un fork en estos dos eventos. Un comando `git` dentro de `run` todavía puede descargarlo.
- [2 de diciembre de 2026](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2): en repositorios públicos, `pull_request_target` está bloqueado, salvo que una política del repositorio o de la organización lo permita.

Esta lección se leyó en la documentación, no se ejecutó: act no imita los forks, su token ni estos bloqueos.

## Errores comunes

Cambiar a `pull_request_target` porque el secreto llega vacío en un fork: está vacío para protegerte. Activar `allow-unsafe-pr-checkout` para poner en verde un checkout en rojo: el nombre de la opción es la advertencia. Confiar en un archivo que la ejecución no confiable guardó como artefacto: un `workflow_run` que lo ejecuta tiene el mismo problema.

## Seguridad

Por defecto, un repositorio público pide tu aprobación antes de ejecutar los workflows de quien [contribuye por primera vez](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks). Antes de pulsar el botón, lee el diff, empezando por `.github/workflows` y las pruebas. Esa aprobación [no cubre](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) `pull_request_target`, que se ejecuta sin preguntar cuando está permitido.

## Actividad guiada

Alguien escribió `practice/m04/pull-requests-from-forks/start/tests.yml` para que las pruebas de un fork pudieran usar una clave. El archivo es un mal ejemplo: léelo y no lo copies a un repositorio. En la carpeta de la guía:

```bash
python practice/check.py m04/pull-requests-from-forks
```

```text
Checking practice/m04/pull-requests-from-forks/start/tests.yml
problem: missing trigger: pull_request
problem: permission not needed: contents: write
problem: pull_request_target downloads the code of a pull request: job test, step 1
problem: on.pull_request_target: expected (nothing), found {"types": ["opened", "synchronize"]}
problem: jobs.test.steps.0.with: expected {"persist-credentials": "false"}, found {"persist-credentials": "false", "ref": "${{ github.event.pull_request.head.sha }}", "allow-unsafe-pr-checkout": "true"}
problem: jobs.test.steps.2.env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
Result: 6 problem(s).
```

1. ¿Qué tres cosas juntas hacen peligroso este archivo? ¿Qué cambia si quitas solo una?
2. En tu repositorio público, ¿se ejecutaría hoy este workflow? ¿Es una razón para dejarlo ahí?
3. Repáralo. Si una prueba realmente necesita la clave, ¿cuándo puede ejecutarse?

Compara con la [respuesta](../answers/README.es.md#pull-requests-de-forks).

## Resumen

Prueba las contribuciones con `pull_request`, un token que solo lee y ningún secreto. Nunca juntes un evento de confianza con el código del pull request. Los nuevos bloqueos de GitHub ayudan, pero cumplir la regla depende de ti.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Inyección de script](../script-injection/README.es.md) · [Siguiente: Fijar actions](../pinning-actions/README.es.md)
