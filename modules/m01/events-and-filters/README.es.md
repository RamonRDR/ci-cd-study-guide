# Eventos y filtros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir los eventos, ramas y rutas que inician un workflow y explicar una ejecución que no empezó

## Prerrequisitos

[Anatomía de un workflow](../anatomy-of-a-workflow/README.es.md).

## Conceptos

"Hice el push y no pasó nada" es uno de los problemas más comunes, y no muestra ningún mensaje de error. Para resolverlo, sigue el camino que sigue GitHub. Algo ocurre en el repositorio, GitHub [busca archivos de workflow](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) en el commit de ese evento, y cada archivo decide por su clave `on`.

- **El archivo debe estar en ese commit.** Un workflow que solo existe en `main` no se ejecuta para un push a una rama antigua que no lo tiene.
- **`branches`** filtra por nombre. En `push`, es la rama que recibió el commit. En `pull_request`, es la rama que recibirá el cambio.
- **`paths`** pide al menos un archivo cambiado que coincida. El patrón empieza en la raíz del repositorio: `*` se detiene en una `/`, y `**` atraviesa carpetas.
- **`types`** elige la actividad de un pull request. Sin ella, el workflow se ejecuta cuando el pull request [se abre, se reabre o recibe commits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) (`synchronize`).

Si un evento tiene `branches` y `paths`, ambos deben coincidir. Dos cosas más impiden una ejecución: un mensaje de commit con [`[skip ci]`](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs) y un pull request con conflicto de merge.

## Ejemplos

Esta es solo la parte `on` de un workflow:

```yaml
on:
  push:
    branches: [main, "release/**"]
  pull_request:
    paths: ["app/**", "*.md"]
```

## Resultados esperados

Los resultados vienen de leer las [reglas de GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) en diciembre de 2026, no de una ejecución:

| Qué ocurrió | ¿Se ejecuta? | Por qué |
|---|---|---|
| Push a `release/1.0` | Sí | El nombre coincide con `release/**` |
| Push a `fix-limit`, sin pull request | No | Ningún patrón tiene ese nombre |
| Pull request que cambia `app/stock.py` | Sí | Un archivo cambiado basta |
| Pull request que cambia solo `docs/notes.md` | No | `*.md` vale solo para la carpeta raíz |
| Pull request que cambia solo `tests/test_stock.py` | No | Las pruebas se olvidaron en `paths` |

## Errores comunes

Dejar el patrón `*.md` sin comillas: en YAML, un valor no puede empezar con `*`. Olvidar el propio archivo de workflow en `paths`: cambias el pipeline y nada prueba el cambio. Usar `paths` en un check obligatorio antes del merge: una ejecución que nunca empieza deja el check pendiente, y un módulo posterior lo resuelve.

## Seguridad

Un filtro ahorra tiempo, pero no es una protección. Quien puede escribir un mensaje de commit puede escribir `[skip ci]`. No leas "ningún check rojo" como "el cambio se probó": busca la ejecución.

## Actividad guiada

Un equipo usa el workflow de `practice/m01/events-and-filters/start/tests.yml`, en un repositorio cuya rama principal es `main`. Tres personas se quejan:

1. "Integré un cambio en main, y no apareció ninguna ejecución."
2. "Aunque corrijamos eso, un cambio en las pruebas o en este workflow no lo iniciaría."
3. "Mi pull request estaba verde. Envié un commit más, y nunca se probó."

Para cada queja, encuentra la línea que la explica. Después pregunta al verificador, en la carpeta de la guía:

```bash
python practice/check.py m01/events-and-filters
```

```text
Checking practice/m01/events-and-filters/start/tests.yml
problem: on.push.branches: expected ["main"], found ["master"]
problem: on.push.paths: expected ["app/**", "tests/**", ".github/workflows/tests.yml"], found ["app/**"]
problem: on.pull_request.types: expected (nothing), found ["opened"]
Result: 3 problem(s).
```

Repara el archivo. Después di por qué actionlint, del módulo anterior, no encuentra nada malo en el archivo inicial. Compara con la [respuesta](../answers/README.es.md#eventos-y-filtros).

## Resumen

Una ejecución empieza cuando el archivo está en el commit, el evento está en la lista y todos los filtros de ese evento coinciden. Cuando nada empieza, comprueba esos tres puntos en ese orden, después el mensaje del commit y un conflicto de merge.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Anatomía de un workflow](../anatomy-of-a-workflow/README.es.md) · [Siguiente: Jobs y runners](../jobs-and-runners/README.es.md)
