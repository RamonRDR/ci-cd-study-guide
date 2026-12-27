# Expresiones y condiciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir condiciones que ejecutan un step solo cuando corresponde y predecir su resultado

## Prerrequisitos

[Variables y contextos](../variables-and-contexts/README.es.md).

## Conceptos

Algunos pasos no deben ejecutarse siempre: un mensaje para los pull requests, un anuncio solo para `main`. La clave `if` recibe una expresión, y el paso o el job se ejecuta solo cuando el resultado es verdadero. Un paso que no se ejecuta se marca como omitido, y eso no es un fallo.

Una expresión compara con `==` y `!=`, y une con `&&` (y), `||` (o) y `!` (no). Los textos usan comillas simples. En `if`, las marcas `${{ }}` son opcionales, excepto cuando la expresión empieza con `!`, que tiene otro significado en YAML.

Tres reglas explican la mayoría de las sorpresas:

- Un texto es falso solo cuando está vacío. Los valores de `env`, de `vars` y de los outputs son siempre texto, así que `'false'` es verdadero.
- Un texto comparado con un booleano se convierte antes en número. `'false'` no es un número, así que es distinto de `false` y también de `true`.
- Dos textos se comparan sin mirar mayúsculas y minúsculas.

Entonces compara texto con texto: `vars.SHOW_VERSION == 'true'`. La [referencia de expresiones](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions), leída en diciembre de 2026, también enumera funciones como `contains` y `startsWith`.

## Ejemplos

El valor es `"false"`, y seis pasos preguntan por él de formas distintas:

```yaml
name: Conditions
on: [push, pull_request]

permissions:
  contents: read

env:
  PUBLISH: "false"

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: A
        if: env.PUBLISH
        run: echo "A runs"
      - name: B
        if: env.PUBLISH == 'true'
        run: echo "B runs"
      - name: C
        if: env.PUBLISH == false
        run: echo "C runs"
      - name: D
        if: env.PUBLISH == 'FALSE'
        run: echo "D runs"
      - name: E
        if: vars.NOT_CREATED == ''
        run: echo "E runs"
      - name: F
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        run: echo "F runs"
```

## Resultados esperados

Con act y un push en `main`, se ejecutaron cuatro pasos:

```text
A runs
D runs
E runs
F runs
```

El paso A es la trampa: el valor dice "false", y el paso se ejecuta. Solo B hace la pregunta correcta. El paso C parece correcto y no se ejecuta ni con "false" ni con "true".

## Errores comunes

Dejar texto fuera de las marcas, como en `if: ${{ env.PUBLISH }} == 'true'`: el resultado es un texto largo, que nunca está vacío, así que el paso siempre se ejecuta. Comparar `github.ref` con `main`: el valor es `refs/heads/main`, y el nombre corto está en `github.ref_name`. Usar comillas dobles dentro de una expresión: es un error.

## Seguridad

Una condición incorrecta no pone roja la ejecución. Publica cuando no debería, u omite una comprobación en la que todos confían. Cuando una condición protege algo importante, prueba los dos lados: un caso que debe ejecutarse y uno que no.

## Actividad guiada

En `practice/m02/expressions-and-conditions/start/checks.yml`, tres pasos tienen una condición con un error. El equipo quiere esto: mostrar la versión solo cuando la variable `SHOW_VERSION` del repositorio es `true`; saludar solo a los pull requests; anunciar solo un push en `main`. Antes de usar el verificador, escribe para cada paso: con un push en `main` y la variable `SHOW_VERSION` con el texto `false`, ¿se ejecuta?

```bash
python practice/check.py m02/expressions-and-conditions
```

```text
Checking practice/m02/expressions-and-conditions/start/checks.yml
problem: jobs.test.steps.3.if: expected vars.SHOW_VERSION == 'true', found vars.SHOW_VERSION
problem: jobs.test.steps.4.if: expected github.event_name == 'pull_request', found ${{ github.event_name }} == 'pull_request'
problem: jobs.test.steps.5.if: expected github.event_name == 'push' && github.ref == 'refs/heads/main', found github.event_name == 'push' && github.ref == 'main'
Result: 3 problem(s).
```

El verificador cuenta las posiciones desde 0, así que `steps.3` es el cuarto paso. En este ejercicio solo acepta el texto exacto que pide. Repara el archivo y compara con la [respuesta](../answers/README.es.md#expresiones-y-condiciones).

## Resumen

`if` decide si un paso o un job se ejecuta. Los valores de fuera son texto, cualquier texto que no está vacío es verdadero, y toda la comparación debe estar dentro de la misma expresión. Prueba también el caso que no debe ejecutarse.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Variables y contextos](../variables-and-contexts/README.es.md) · [Siguiente: Outputs de steps y jobs](../step-and-job-outputs/README.es.md)
