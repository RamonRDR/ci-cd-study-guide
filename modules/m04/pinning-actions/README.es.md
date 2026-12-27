# Fijar actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fijar el commit exacto de cada action por SHA o lockfile y decir qué queda fuera

## Prerrequisitos

[Pull requests de forks](../pull-requests-from-forks/README.es.md) y [Usar actions](../../m01/using-actions/README.es.md), donde fijaste la primera action.

## Conceptos

Ya escribes el commit completo de cada action. Eso fija el código de ese repositorio, y solo ese. Una action puede traer otro código cuando se ejecuta, y ese código tiene sus propias versiones:

| Qué se ejecuta | ¿Lo fija el SHA de tu archivo? | Qué lo fija |
|---|---|---|
| La propia action | Sí | El SHA o el lockfile |
| Una action usada dentro de ella | Solo si su autor usó un SHA | El lockfile |
| Un programa que descarga | No | Una versión exacta en `with`, si comprueba el archivo |
| Una imagen de contenedor | No | El digest `@sha256:` |
| La imagen del runner | No | Nada: `ubuntu-latest` cambia |

El lockfile, `.github/workflows/actions.lock`, resuelve la segunda fila. El programa que lo escribe sigue las actions dentro de las actions y [registra un commit para cada una](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). GitHub ejecuta solo lo registrado. No cubre imágenes, descargas ni un workflow reutilizable de otro repositorio.

## Ejemplos

Primero, la fila que sorprende. La action `upload-pages-artifact` está hecha de pasos, y uno de ellos usa otra action. Estas son las líneas en dos de sus versiones, leídas el 27 de diciembre de 2026:

```text
v3.0.1: uses: actions/upload-artifact@v4
v5.0.1: uses: actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a # v7.0.1
```

Para comprobar un commit, pregunta al repositorio de la action. El `*` muestra también una segunda línea que tienen algunas etiquetas:

```bash
git ls-remote https://github.com/actions/checkout "refs/tags/v6.0.3*"
```

Para usar un lockfile, necesitas la [GitHub CLI](https://cli.github.com/) con tu inicio de sesión. La [extensión](https://github.com/github/gh-actions-lock) lee los workflows, escribe el lockfile y después puede comprobarlo sin cambiar nada:

```bash
gh extension install github/gh-actions-lock
gh actions-lock
gh actions-lock --verify
```

## Resultados esperados

`git ls-remote` dio esto:

```text
9f698171ed81b15d1823a05fc7211befd50c8ae0	refs/tags/v6.0.3
df4cb1c069e1874edd31b4311f1884172cec0e10	refs/tags/v6.0.3^{}
```

Dos líneas significan que la etiqueta es un objeto con su propio mensaje. El commit es el de la línea con `^{}`, y ese es el SHA que debes usar. Una etiqueta con una sola línea apunta directamente al commit.

El lockfile no se generó para esta lección, porque necesita iniciar sesión en GitHub. Esta es una parte del que la extensión usa en su propio repositorio, leída en diciembre de 2026:

```text
workflows:
    '.github/workflows/verify-lockfile.yml':
        - 'actions/checkout@v7.0.1'
dependencies:
    'actions/checkout@v7.0.1':
        ref: 'v7.0.1'
        commit: 'sha1-3d3c42e5aac5ba805825da76410c181273ba90b1'
        owner_id: 44036562
        repo_id: 197814629
```

Es el mismo commit que usas. Los dos números identifican al dueño y al repositorio, así que otra persona que tome un nombre abandonado no ocupa su lugar. Una action que usa otras también tiene una lista `uses`.

## Errores comunes

Editar el lockfile a mano: ejecuta la extensión otra vez y revisa la diferencia. Cambiar un `uses` y olvidar ejecutarla: la action no está en el lockfile, y la ejecución se rechaza. Borrar el lockfile para que desaparezca un error: también borras las versiones que habías revisado.

## Seguridad

Toma un SHA del repositorio de la action, nunca de un fork: GitHub puede mostrar un commit de un fork [en la dirección del original](https://docs.github.com/en/actions/reference/security/secure-use). `git ls-remote` con la etiqueta evita ese error. Y una versión fija no es una versión buena: alguien todavía tiene que leerla.

## Actividad guiada

El workflow `practice/m04/pinning-actions/start/tests.yml` ejecuta las pruebas dos veces, una en el runner y otra dentro de un contenedor. Tres cosas no están fijadas o son falsas. En la carpeta de la guía:

```bash
python practice/check.py m04/pinning-actions
```

```text
Checking practice/m04/pinning-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: job in-container: image without a tag and a digest: container: python:3.12-slim
problem: jobs.test.steps.1.uses: expected actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0, found actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97
problem: jobs.in-container.container: expected python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76, found python:3.12-slim
Result: 4 problem(s).
```

1. La línea de setup-python tiene un SHA completo. Usa `git ls-remote` para descubrir qué es falso en ella.
2. Repara el archivo. El digest de la imagen está en la primera línea de `stockline/Dockerfile`.
3. Una persona del equipo fija `upload-pages-artifact` versión 3.0.1 por su SHA y dice que todo está fijo. ¿Qué respondes?

Compara con la [respuesta](../answers/README.es.md#fijar-actions).

## Resumen

Un SHA fija una action. Para las actions dentro de ella, usa el lockfile o lee su `action.yml`. Para las imágenes, usa el digest. Comprueba el SHA con la etiqueta en el repositorio original, porque el comentario no prueba nada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pull requests de forks](../pull-requests-from-forks/README.es.md) · [Siguiente: Actualizar dependencias](../updating-dependencies/README.es.md)
