# Usar actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir entre una action y un comando, y leer las entradas y el origen de una action

## Prerrequisitos

[Steps y shells](../steps-and-shells/README.es.md).

## Conceptos

Una action es un programa que escribió otra persona, y se ejecuta con el mismo acceso que tu job. Así que pregunta primero si la necesitas.

| Usa un comando cuando | Usa una action cuando |
|---|---|
| Una o dos líneas hacen el trabajo | El trabajo habla con GitHub, como checkout o caché |
| Quieres ejecutar la misma línea en tu equipo | Oculta diferencias reales entre sistemas, como instalar Python |

Cada action tiene un archivo llamado `action.yml` en la raíz de su repositorio. Lee tres partes: `inputs` son los nombres que puedes escribir en `with`, `default` es lo que ocurre cuando no escribes nada, y `runs` dice qué se ejecuta.

Después de `@` va la versión. Una etiqueta como `v7` es un nombre que su dueño puede mover a otro código en cualquier momento. Un SHA de commit completo es el propio código, y el comentario de al lado es solo para las personas. GitHub trata el SHA de una versión publicada como [la opción más segura](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses) después de `@`.

Desde el [28 de octubre de 2026](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available) hay otra forma: un lockfile, `.github/workflows/actions.lock`, registra el commit de cada action, y el workflow conserva una etiqueta legible. Es opcional y también cubre las actions usadas dentro de otras. En diciembre de 2026, la [página de seguridad](https://docs.github.com/en/actions/reference/security/secure-use) de GitHub recomienda primero el lockfile, y el SHA donde un lockfile no es posible. Esta guía fija por SHA en el propio workflow, para que veas qué se ejecuta en el archivo que estás leyendo.

## Ejemplos

Antes de usar una action, comprueba qué commit tiene su versión. Este comando solo lee:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
```

Después abre el archivo `action.yml` [en ese commit](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/action.yml). Esta es una parte, con descripciones cortas:

```yaml
inputs:
  python-version:
    description: "Version range or exact version"
  check-latest:
    description: "Look for the latest version"
    default: false
runs:
  using: 'node24'
  main: 'dist/setup/index.js'
```

## Resultados esperados

El primer comando dio esto el 27 de diciembre de 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

`v7` y `v7.1.0` son el mismo commit hoy. Cuando aparezca la versión 7.2.0, `v7` probablemente se moverá a ella, y un workflow que usa `@v7` cambiará sin un commit en tu repositorio.

## Errores comunes

Escribir una entrada que no existe: GitHub da solo una advertencia, y la action funciona como si no hubieras escrito nada. Escribir `python-version: 3.10` sin comillas: YAML lee el número 3.1. Copiar un SHA de un foro: tómalo del repositorio de la action.

## Seguridad

Un SHA fijo evita sorpresas, no código malo: sigues confiando en lo que hace ese commit. También envejece. Revisa las versiones cada cierto tiempo, lee qué cambió y actualiza el SHA y el comentario juntos.

## Actividad guiada

En `practice/m01/using-actions/start/tests.yml`, tres cosas sobre las actions están mal. Un repositorio que no exige SHA mostraría una ejecución verde de todos modos. Abre el `action.yml` de [checkout](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml) y el de setup-python de arriba, y responde:

1. ¿Qué versión de Python ejecuta las pruebas?
2. ¿Qué hace checkout con la clave de acceso cuando nadie dice nada?
3. ¿Es `python -m unittest discover -s tests` un buen candidato para una action?

Después pregunta al verificador y repara el archivo:

```bash
python practice/check.py m01/using-actions
```

```text
Checking practice/m01/using-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: jobs.test.steps.0.with.persist-credentials: expected false, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected 3.12, found (nothing)
Result: 3 problem(s).
```

Compara con la [respuesta](../answers/README.es.md#usar-actions).

## Resumen

Prefiere un comando cuando es corto. Cuando uses una action, lee sus entradas y valores por defecto, encuentra el commit de la versión y fija ese commit con la versión en un comentario.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Steps y shells](../steps-and-shells/README.es.md) · [Siguiente: Ejecuciones manuales y programadas](../manual-and-scheduled-runs/README.es.md)
