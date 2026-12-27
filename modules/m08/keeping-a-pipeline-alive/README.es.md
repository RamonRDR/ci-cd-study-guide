# Mantener un pipeline al día

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Prepararse para cambios de runner, action y plataforma antes de que rompan el pipeline

## Prerrequisitos

[Uso y coste](../usage-and-cost/README.es.md) y el `dependabot.yml` de [Actualizar dependencias](../../m04/updating-dependencies/README.es.md).

## Conceptos

Un pipeline que nadie toca todavía puede romperse, porque se apoya en cosas que son de otros. Casi siempre avisan antes. El problema es que nadie está leyendo.

| Lo que cambia | Lo que ocurrió u ocurrirá |
|---|---|
| Una etiqueta como `ubuntu-latest` | Pasa a la imagen nueva [a lo largo de uno o dos meses](https://github.com/actions/runner-images), así que dos ejecuciones del mismo día pueden diferir |
| Una imagen fija, como `ubuntu-22.04` | [Termina el 17 de abril de 2027](https://github.com/actions/runner-images/issues/14254). Antes, sus jobs fallan a propósito durante algunas horas en días anunciados |
| El programa que ejecuta las actions | Node 20 [salió de los runners el 23 de septiembre de 2026](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions). Las actions hechas para él necesitan una versión para Node 24 |
| Tu lenguaje | Python 3.12 recibe correcciones de seguridad [hasta octubre de 2028](https://devguide.python.org/versions/) |
| Un repositorio público sin movimiento | Tras 60 días sin actividad, GitHub [apaga sus programaciones](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) |

Fijar no evita esto. Una action fijada por SHA tiene los mismos bytes, pero el runner debajo de ella cambia. Fijar elige cuándo cambias; no te libra de cambiar.

## Ejemplos

Primero, conoce de qué dependes. En `stockline-practice`, esto lista cada action, imagen y versión de los workflows. En Bash:

```bash
grep -rhoE "(uses|runs-on|python-version|image): .*" .github | sort | uniq -c
```

En PowerShell:

```powershell
Get-ChildItem .github -Recurse -Include *.yml | Select-String "(uses|runs-on|python-version|image): .*" | ForEach-Object { $_.Matches.Value } | Group-Object -CaseSensitive | Sort-Object Name | Format-Table Count, Name -Wrap
```

Después escribe una página en el repositorio, por ejemplo `docs/pipeline.md`, con una línea para cada cosa: qué es, quién la mira, dónde salen las noticias y la próxima fecha.

## Resultados esperados

Solo con el `tests.yml` de [Un pipeline más rápido](../../m03/a-faster-pipeline/README.es.md), en un equipo Linux, con los números largos acortados. Tu lista es más larga:

```text
      1 image: postgres:17-alpine@sha256:84962f84...
      3 python-version: "3.12"
      4 runs-on: ubuntu-latest
      3 uses: actions/checkout@3d3c42e5... # v7.0.1
      3 uses: actions/setup-python@6d4fd22b... # v7.1.0
```

Cinco cosas que vigilar, y el `dependabot.yml` de esta guía solo busca actions y paquetes de Python. Las otras tres necesitan una persona o una prueba. Un calendario pequeño basta:

| Cuándo | Qué |
|---|---|
| Cada semana | Revisar las actualizaciones de Dependabot y el resultado de `next-python.yml` |
| Cada mes | Leer las advertencias de una ejecución verde y las [novedades de Actions](https://blog.github.com/changelog/?label=actions) |
| Cada tres meses | Comprobar las fechas de la página y que cada responsable sigue en el equipo |

## Errores comunes

Leer solo ejecuciones rojas: el aviso de que algo terminará aparece en las verdes. Fijar `ubuntu-24.04` para "resolver" un problema de la imagen nueva, sin fecha para salir: el problema vuelve cuando esa imagen termine. Escribir "el equipo" como responsable: nadie abre la página.

## Seguridad

Cerca de una fecha, alguien encontrará una variable o un ajuste que mantiene funcionando la versión antigua. Compra unos días y suele mantener una versión sin correcciones de seguridad. La de Node 20 tenía "unsecure" en el nombre y dejó de funcionar el día de la retirada. Si usas una, escribe la fecha para quitarla en el mismo commit.

## Actividad guiada

Hoy es 27 de diciembre de 2026, y recibes el pipeline de otro equipo. Esto es lo que encuentras:

1. Un job de release usa `runs-on: ubuntu-22.04`. Solo se ejecuta cuando hay una etiqueta, unas dos veces al año.
2. Una action fijada por SHA tiene `using: node20` en su `action.yml`. Su repositorio no tiene un commit desde hace tres años.
3. Una comprobación de seguridad semanal, por `schedule`, en un repositorio público cuyo último commit fue en agosto. La pestaña Actions no muestra ningún fallo.
4. Las pruebas usan Python 3.12.

Para cada uno, di qué está pasando ahora o en qué fecha se romperá, y el siguiente paso. Después pon los cuatro en el orden en que trabajarías.

Un caso más: es 30 de marzo de 2027, 15:00 UTC. Un job en `ubuntu-22.04` falla antes de su primer paso. Después de las 00:00 UTC, alguien lo vuelve a ejecutar y queda verde. ¿Qué pasó y qué significa el verde? El anuncio de la imagen, en la tabla de arriba, tiene los días. Compara con la [respuesta](../answers/README.es.md#mantener-un-pipeline-al-día).

## Resumen

Lista de qué depende el pipeline, da a cada elemento una persona responsable, una fuente de noticias y una fecha, y prueba la próxima versión antes de que sea obligatoria. El aviso casi siempre existe; el trabajo es tener a alguien que lo lea.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Uso y coste](../usage-and-cost/README.es.md)
