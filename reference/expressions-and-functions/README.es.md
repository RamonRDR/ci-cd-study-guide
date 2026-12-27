# Expresiones y funciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Cómo comparar valores y las funciones que deciden si un paso o un job se ejecuta.

## ${{ }}

Marca una expresión. GitHub Actions la reemplaza por su valor antes de que empiece el shell.

**Sintaxis**

```text
${{ EXPRESSION }}
```

**Ejemplo**

```yaml
- name: Show the branch
  env:
    BRANCH: ${{ github.ref_name }}
  run: echo "$BRANCH"
```

**Cuidado:** En `if` las marcas son opcionales, excepto cuando la expresión empieza con `!`. Dentro de `run`, escriben el propio script, así que usa `env` para texto de afuera.

**Aprende:** [Variables y contextos](../../modules/m02/variables-and-contexts/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions)

## ==

Compara dos valores. Lo opuesto es `!=`. Los textos van entre comillas simples, y las mayúsculas no hacen diferencia.

**Sintaxis**

```text
VALUE == 'TEXT'
VALUE != 'TEXT'
```

**Ejemplo**

```yaml
if: vars.SHOW_VERSION == 'true'
```

**Cuidado:** Los valores de `env`, `vars` y los outputs son texto, así que compáralos con `'true'`, nunca con `true`. Solo, el texto `'false'` cuenta como verdadero.

**Aprende:** [Expresiones y condiciones](../../modules/m02/expressions-and-conditions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## A && B || C

Funciona como "si A, entonces B, si no C", para elegir entre dos valores en una línea.

**Sintaxis**

```text
${{ CONDITION && VALUE || OTHER_VALUE }}
```

**Ejemplo**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
```

**Cuidado:** Si B está vacío, es `false` o es 0, el resultado es C aunque A sea verdadero.

**Aprende:** [Concurrencia](../../modules/m02/concurrency/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## startsWith()

Es verdadera cuando un texto empieza con otro, por ejemplo para reconocer una etiqueta de versión.

**Sintaxis**

```text
startsWith(TEXT, START)
```

**Ejemplo**

```yaml
if: startsWith(github.ref, 'refs/tags/v')
```

**Cuidado:** `github.ref` tiene el nombre completo, así que `startsWith(github.ref, 'v')` siempre es falso.

**Aprende:** [Publicar en un registry](../../modules/m05/publishing-to-a-registry/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#startswith)

## contains()

Es verdadera cuando una lista tiene un valor o cuando un texto tiene otro adentro.

**Sintaxis**

```text
contains(LIST_OR_TEXT, VALUE)
```

**Ejemplo**

```yaml
if: ${{ !cancelled() && contains(needs.*.result, 'failure') }}
```

**Cuidado:** En un texto, acepta cualquier parte: `contains(github.ref, 'main')` también es verdadera para la rama `maintenance`. Para pedir una rama, usa `==`.

**Aprende:** [Expresiones y condiciones](../../modules/m02/expressions-and-conditions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#contains)

## join()

Une los valores de una lista en un texto, por ejemplo los resultados de todos los jobs en `needs`.

**Sintaxis**

```text
join(LIST, 'SEPARATOR')
```

**Ejemplo**

```yaml
- name: Every job must have passed
  env:
    RESULTS: ${{ join(needs.*.result, ' ') }}
  run: test "$RESULTS" = "success success success"
```

**Cuidado:** Sin un separador, usa una coma. Cuando agregas un job a `needs`, el texto esperado también necesita un `success` más.

**Aprende:** [Checks obligatorios](../../modules/m03/required-checks/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#join)

## failure()

Es verdadera cuando un paso anterior falló o, en un job, cuando falló un job anterior de la cadena.

**Sintaxis**

```yaml
if: failure()
```

**Ejemplo**

```yaml
- name: Show the log of the container
  if: failure()
  run: docker logs stockline
```

**Cuidado:** Un job omitido no es un job que falló, y una falla permitida por `continue-on-error` no cuenta.

**Aprende:** [Funciones de estado y limpieza](../../modules/m02/status-functions-and-cleanup/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#failure)

## always()

Ejecuta el paso o el job en todos los casos, también después de una falla o de una cancelación. Resérvala para una limpieza corta.

**Sintaxis**

```yaml
if: always()
```

**Ejemplo**

```yaml
- name: Remove the container
  if: always()
  run: docker rm --force --volumes stockline
```

**Cuidado:** Nunca la uses en un job que publica o despliega: ignora el resultado de las pruebas.

**Aprende:** [Funciones de estado y limpieza](../../modules/m02/status-functions-and-cleanup/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#always)

## !cancelled()

Ejecuta el paso o el job después de un éxito o una falla, pero no después de una cancelación. Es la opción correcta para guardar evidencia.

**Sintaxis**

```yaml
if: ${{ !cancelled() }}
```

**Ejemplo**

```yaml
- name: Write the report
  if: ${{ !cancelled() }}
  run: coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
```

**Cuidado:** Aquí las marcas `${{ }}` no son opcionales: en YAML, un valor que empieza con `!` tiene otro significado.

**Aprende:** [Funciones de estado y limpieza](../../modules/m02/status-functions-and-cleanup/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Contextos](../contexts/README.es.md) · [Siguiente: Archivos de entorno y comandos](../environment-files-and-commands/README.es.md)
