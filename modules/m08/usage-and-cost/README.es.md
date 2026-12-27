# Uso y coste

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Estimar lo que consume un pipeline y eliminar desperdicio antes de eliminar comprobaciones

## Prerrequisitos

[Workflows reutilizables](../reusable-workflows/README.es.md) y las mediciones de [Un pipeline más rápido](../../m03/a-faster-pipeline/README.es.md).

## Conceptos

En diciembre de 2026, las máquinas estándar de GitHub son gratuitas para repositorios públicos, así que tu repositorio de práctica no cuesta nada. En uno privado, quien es dueño del repositorio paga por tiempo y almacenamiento. Estos son los [precios](https://docs.github.com/en/billing/reference/actions-runner-pricing) de ese mes, en dólares. Cambian, así que lee la página antes de decidir:

| Máquina | Un minuto |
|---|---|
| Linux, 2 núcleos | US$ 0.006 |
| Windows, 2 núcleos | US$ 0.010 |
| macOS, 3 o 4 núcleos | US$ 0.062 |

El plan gratuito [incluye](https://docs.github.com/en/billing/concepts/product-billing/github-actions) US$ 12 por mes, el valor de 2000 minutos de Linux, y 500 MB para artefactos y paquetes. Sin un método de pago, los jobs se detienen cuando se acaba. Los textos más antiguos hablan de "multiplicadores" para Windows y macOS; ahora los precios diferentes cumplen esa función.

El tiempo se cuenta por job, y cada uno se redondea hacia arriba, a un minuto entero. Así que la estimación es una multiplicación: ejecuciones por mes, por los minutos redondeados de los jobs, por el precio. Aunque sea gratis, el mismo número dice cuánto espera la gente.

Recorta en este orden, porque los primeros elementos no quitan ninguna comprobación:

1. Ejecuciones que repiten otra: el mismo commit por `push` y por `pull_request`, una programación sin cambios.
2. Ejecuciones que nadie leerá: commits antiguos de un pull request, con `concurrency`.
3. Archivos que nadie descargará: `retention-days`.
4. Trabajo hecho dos veces: caché, y jobs muy pequeños que podrían ser uno.
5. Solo entonces, combinaciones de una matriz. Pásalas a una ejecución semanal antes de borrarlas.

## Ejemplos

Estima `tests.yml` como si el repositorio fuera privado. Tiene cuatro jobs en Linux, y suponemos que cada uno tarda menos de un minuto:

```python
import math

LINUX = 0.006
seconds = [25, 20, 40, 5]  # lint, test, postgres, result: invented times
minutes = sum(math.ceil(value / 60) for value in seconds)
print(minutes, "minutes per run,", sum(seconds), "seconds of work")
print("300 runs per month: $%.2f" % (300 * minutes * LINUX))
```

Para usar tus números, abre una ejecución y mira el tiempo de cada job. En un repositorio privado, ["Usage"](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time), en la misma página, muestra los minutos que cuentan.

## Resultados esperados

El programa, ejecutado en un equipo Linux, dice:

```text
4 minutes per run, 90 seconds of work
300 runs per month: $7.20
```

Cuatro minutos para 90 segundos: la diferencia es el redondeo. El job `result` tarda 5 segundos y cuesta lo mismo que `postgres`. Aun así vale la pena, porque es lo que protege `main`. Este es el tipo de decisión que un número ayuda a tomar.

## Errores comunes

Quitar Windows de la matriz antes de mirar la programación: pierdes una comprobación y conservas el mayor desperdicio. Añadir un filtro de `paths` a un workflow con un check obligatorio: nunca da resultado, como viste en [Checks obligatorios](../../m03/required-checks/README.es.md). Olvidar los nuevos intentos: cada uno cuenta otra vez.

## Seguridad

Un aumento repentino del uso también es señal de un ataque: alguien puede estar usando tus runners para su propio trabajo. Mantén los límites de tiempo y la aprobación de forks. Si añades un método de pago, crea un presupuesto que detenga el uso, no solo uno que envíe un correo.

## Actividad guiada

`practice/m08/usage-and-cost/start/compatibility.yml` prueba Stockline en seis combinaciones. Ningún ruleset lo exige. Supón un repositorio privado y un mes de 30 días con:

- 100 commits enviados a ramas con un pull request abierto y 20 merges a `main`;
- 40 segundos para cada job en Linux y 80 para cada job en Windows;
- un paquete de 2 MB en cada job.

```bash
python practice/check.py m08/usage-and-cost
```

```text
Checking practice/m08/usage-and-cost/start/compatibility.yml
problem: on.push.branches: expected ["main"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 0 * * * *
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found (nothing)
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found (nothing)
problem: jobs.test.steps.4.with.retention-days: expected 7, found 90
Result: 5 problem(s).
```

1. Sin el verificador, cuenta las ejecuciones del mes por origen: ramas, `main` y programación.
2. ¿Cuánto cuesta una ejecución y cuánto el mes? ¿Qué origen es el mayor?
3. Repara el archivo sin quitar ninguna combinación y calcula de nuevo. ¿Los paquetes caben en 500 MB?

Compara con la [respuesta](../answers/README.es.md#uso-y-coste).

## Resumen

Cuenta las ejecuciones, redondea cada job hacia arriba y multiplica por el precio de su máquina. Después quita lo repetido o lo que nadie lee, y solo al final discute una comprobación. Los precios tienen fecha; el método no.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Workflows reutilizables](../reusable-workflows/README.es.md) · [Siguiente: Mantener un pipeline al día](../keeping-a-pipeline-alive/README.es.md)
