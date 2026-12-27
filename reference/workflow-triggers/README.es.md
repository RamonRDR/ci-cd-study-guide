# Disparadores de workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Eventos que inician un workflow y los filtros que los limitan.

## push

Inicia el workflow cuando una rama o una etiqueta recibe commits.

**Sintaxis**

```yaml
on:
  push:
    branches: [BRANCH]
```

**Ejemplo**

```yaml
on:
  push:
    branches: [main]
```

**Cuidado:** Sin filtro, se ejecuta para cada rama y cada etiqueta. El archivo del workflow también debe estar en el commit que envías.

**Aprende:** [Eventos y filtros](../../modules/m01/events-and-filters/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push)

## pull_request

Inicia el workflow cuando un pull request se abre, se reabre o recibe commits.

**Sintaxis**

```yaml
on:
  pull_request:
    branches: [BRANCH]
```

**Ejemplo**

```yaml
on:
  pull_request:
    branches: [main]
```

**Cuidado:** La ejecución usa el commit de merge del pull request, no solo tu último commit. Con un conflicto de merge, no se inicia nada.

**Aprende:** [Eventos y filtros](../../modules/m01/events-and-filters/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

## pull_request_target

Inicia el workflow de la rama predeterminada para un pull request, con acceso al repositorio. Existe para etiquetar o comentar una contribución.

**Sintaxis**

```yaml
on:
  pull_request_target:
    types: [ACTIVITY]
```

**Ejemplo**

```yaml
on:
  pull_request_target:
    types: [opened]
```

**Cuidado:** Nunca descargues ni ejecutes el código del pull request en este evento: el código de una persona desconocida se ejecutaría con tus secretos. Para probarlo, usa `pull_request`. Desde el 2 de diciembre de 2026, los repositorios públicos bloquean este evento, salvo que una política lo permita.

**Aprende:** [Pull requests de forks](../../modules/m04/pull-requests-from-forks/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target)

## workflow_dispatch

Agrega el botón "Run workflow", para que una persona inicie el workflow a mano y complete entradas.

**Sintaxis**

```yaml
on:
  workflow_dispatch:
    inputs:
      NAME:
        type: choice
        options: [VALUE, VALUE]
```

**Ejemplo**

```yaml
on:
  workflow_dispatch:
    inputs:
      detail:
        type: choice
        options: [short, full]
        default: short
```

**Cuidado:** El botón aparece solo después de que el archivo llega a la rama predeterminada.

**Aprende:** [Ejecuciones manuales y programadas](../../modules/m01/manual-and-scheduled-runs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)

## schedule

Inicia el workflow en horarios fijos. Los cinco campos son minuto, hora, día del mes, mes y día de la semana.

**Sintaxis**

```yaml
on:
  schedule:
    - cron: "MINUTE HOUR DAY MONTH WEEKDAY"
```

**Ejemplo**

```yaml
on:
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"
```

**Cuidado:** La hora es UTC, salvo que agregues `timezone`, y una ejecución puede empezar tarde. En un repositorio público, la programación se desactiva después de 60 días sin actividad.

**Aprende:** [Ejecuciones manuales y programadas](../../modules/m01/manual-and-scheduled-runs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## workflow_call

Permite que otro workflow llame a este archivo como un job, con entradas y secretos declarados.

**Sintaxis**

```yaml
on:
  workflow_call:
    inputs:
      NAME:
        type: string
        required: true
```

**Ejemplo**

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
```

**Cuidado:** Cada entrada necesita un `type`. Un secreto que envía quien llama y que este archivo no declara es un error.

**Aprende:** [Workflows reutilizables](../../modules/m08/reusable-workflows/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_call)

## branches

Limita un evento por el nombre de la rama. En `pull_request`, es la rama que recibirá el cambio.

**Sintaxis**

```yaml
on:
  push:
    branches: [PATTERN, PATTERN]
```

**Ejemplo**

```yaml
on:
  push:
    branches: [main, "release/**"]
```

**Cuidado:** Un nombre que no existe, como `master` en un repositorio que usa `main`, no da error. La ejecución simplemente nunca empieza.

**Aprende:** [Eventos y filtros](../../modules/m01/events-and-filters/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpull_requestpull_request_targetbranchesbranches-ignore)

## tags

Inicia el workflow solo cuando se envía una etiqueta con un nombre que coincide, por ejemplo para publicar una release.

**Sintaxis**

```yaml
on:
  push:
    tags: [PATTERN]
```

**Ejemplo**

```yaml
on:
  push:
    tags: ["v*"]
```

**Cuidado:** Si envías más de tres etiquetas a la vez, por ejemplo con `git push --tags`, GitHub no inicia nada. Envía una etiqueta por su nombre.

**Aprende:** [Una release desde una etiqueta](../../modules/m06/release-from-a-tag/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushbranchestagsbranches-ignoretags-ignore)

## paths

Inicia el workflow solo si al menos un archivo cambiado coincide con un patrón.

**Sintaxis**

```yaml
on:
  push:
    paths: [PATTERN, PATTERN]
```

**Ejemplo**

```yaml
on:
  push:
    branches: [main]
    paths: ["app/**", "tests/**", ".github/workflows/tests.yml"]
```

**Cuidado:** No lo uses en el workflow de un check obligatorio. Si la ejecución nunca empieza, el check queda pendiente y bloquea el merge.

**Aprende:** [Checks obligatorios](../../modules/m03/required-checks/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore)

## types

Elige qué actividades de un evento inician el workflow, como la apertura de un pull request.

**Sintaxis**

```yaml
on:
  pull_request:
    types: [ACTIVITY, ACTIVITY]
```

**Ejemplo**

```yaml
on:
  pull_request:
    types: [opened, reopened, synchronize, edited]
```

**Cuidado:** Tu lista reemplaza la predeterminada. Solo con `opened`, los commits que envías después nunca se prueban; `synchronize` cubre ese caso.

**Aprende:** [Eventos y filtros](../../modules/m01/events-and-filters/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onevent_nametypes)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Siguiente: Claves de workflow y job](../workflow-and-job-keys/README.es.md)
