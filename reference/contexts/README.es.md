# Contextos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Grupos de valores que GitHub Actions conoce sobre la ejecución y que lees con `${{ }}`.

## github.event_name

Dice qué evento inició la ejecución, como `push` o `pull_request`.

**Sintaxis**

```text
github.event_name == 'EVENT'
```

**Ejemplo**

```yaml
- name: Greet the pull request
  if: github.event_name == 'pull_request'
  run: echo "Thank you for the change"
```

**Cuidado:** En un workflow reutilizable, es el evento de quien llama, nunca `workflow_call`.

**Aprende:** [Expresiones y condiciones](../../modules/m02/expressions-and-conditions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.ref

Tiene el nombre completo de la rama o de la etiqueta de la ejecución. El nombre corto está en `github.ref_name`.

**Sintaxis**

```text
refs/heads/BRANCH
refs/tags/TAG
refs/pull/NUMBER/merge
```

**Ejemplo**

```yaml
if: github.ref == 'refs/heads/main'
```

**Cuidado:** Compararlo con `main` siempre es falso. El nombre corto es un texto que alguien eligió, así que en un `run` debe llegar por `env`.

**Aprende:** [Expresiones y condiciones](../../modules/m02/expressions-and-conditions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.event

Tiene todos los datos del evento, como el título del pull request. Sus campos cambian con cada evento.

**Sintaxis**

```text
github.event.OBJECT.FIELD
```

**Ejemplo**

```yaml
- name: Check the title
  env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

**Cuidado:** Los títulos, comentarios y mensajes de commit los escriben otras personas. Dentro de `run`, podrían convertirse en un comando, así que pásalos por `env` y usa comillas.

**Aprende:** [Inyección de script](../../modules/m04/script-injection/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## vars.NAME

Lee una variable de configuración creada en la configuración del repositorio. Cambia sin un commit.

**Sintaxis**

```text
vars.NAME
```

**Ejemplo**

```yaml
- name: Show the warehouse
  env:
    WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
  run: echo "$WAREHOUSE"
```

**Cuidado:** Una variable que no se creó es un texto vacío, no un error. El valor no es secreto: nunca guardes una contraseña en ella.

**Aprende:** [Variables y contextos](../../modules/m02/variables-and-contexts/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#vars-context)

## secrets.NAME

Lee un secreto del repositorio o del entorno del job. GitHub reemplaza su valor por `***` en el log.

**Sintaxis**

```text
secrets.NAME
```

**Ejemplo**

```yaml
- name: Look for the key
  env:
    WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
  run: test -n "$WAREHOUSE_KEY"
```

**Cuidado:** Un nombre que no existe llega vacío, igual que todo secreto que creaste, en un pull request de un fork. GitHub no enmascara un valor cortado o cambiado.

**Aprende:** [Secretos](../../modules/m04/secrets/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#secrets-context)

## inputs.NAME

Lee un valor dado por la persona que inició el workflow a mano o por el workflow que lo llamó.

**Sintaxis**

```text
inputs.NAME
```

**Ejemplo**

```yaml
- name: Show the detail
  env:
    DETAIL: ${{ inputs.detail || 'short' }}
  run: echo "$DETAIL"
```

**Cuidado:** En una ejecución programada nadie completa las entradas, y `default` no se usa. Da el valor de ese caso con `||`.

**Aprende:** [Ejecuciones manuales y programadas](../../modules/m01/manual-and-scheduled-runs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#inputs-context)

## matrix.NAME

Lee el valor que este job recibió de la matriz.

**Sintaxis**

```text
matrix.NAME
```

**Ejemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: ${{ matrix.python }}
```

**Cuidado:** Una combinación que viene de `include` tiene solo los nombres escritos allí. Los demás quedan vacíos.

**Aprende:** [Matriz de ejecuciones](../../modules/m02/matrix-builds/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#matrix-context)

## steps.ID.outputs.NAME

Lee una salida de un paso anterior del mismo job. El resultado de ese paso está en `steps.ID.outcome`.

**Sintaxis**

```text
steps.ID.outputs.NAME
```

**Ejemplo**

```yaml
- name: Show the version
  env:
    VERSION: ${{ steps.source.outputs.version }}
  run: echo "$VERSION"
```

**Cuidado:** Un job ve solo sus propios pasos. Para el valor de otro job, usa `outputs`, `needs` y `needs.JOB.outputs.NAME`.

**Aprende:** [Outputs de steps y jobs](../../modules/m02/step-and-job-outputs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#steps-context)

## needs.JOB.result

Da el resultado de un job en `needs`: `success`, `failure`, `cancelled` o `skipped`.

**Sintaxis**

```text
needs.JOB.result
```

**Ejemplo**

```yaml
if: ${{ !cancelled() && needs.package.result != 'success' }}
```

**Cuidado:** Sin una función como `failure()` o `!cancelled()`, el job se omite antes de que la comparación importe. Solo aparecen aquí los jobs listados en `needs`.

**Aprende:** [Dependencias entre jobs](../../modules/m02/job-dependencies/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#needs-context)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Claves de step](../step-keys/README.es.md) · [Siguiente: Expresiones y funciones](../expressions-and-functions/README.es.md)
