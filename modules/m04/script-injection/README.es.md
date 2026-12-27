# Inyección de script

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer texto externo que se convierte en comando y pasarlo de forma segura

## Prerrequisitos

[Secretos](../secrets/README.es.md).

## Conceptos

Antes de ejecutar un paso, GitHub reemplaza cada `${{ }}` por su valor y escribe el resultado en un script. Solo después lo lee el shell. Así que el shell no puede saber qué parte escribiste tú y qué parte vino de fuera.

Si el valor es un texto que eligió otra persona, esa persona puede escribir una parte de tu script. Eso es una inyección de script. Las fuentes más comunes son:

- el título y el texto de un pull request o una issue, los comentarios y los mensajes de commit;
- el nombre de una rama: Git acepta nombres con `$`, paréntesis y comillas;
- una entrada de `workflow_dispatch`, cuando es texto libre;
- una salida de un paso que leyó uno de estos elementos.

La solución tiene dos mitades. Pasa el texto por `env`, para que nunca entre en el script. Después usa la variable del shell entre comillas dobles, `"$TITLE"`, para que siga siendo un solo valor.

## Ejemplos

Este paso solo acepta títulos que empiezan con una palabra como `fix:`. La primera forma es un mal ejemplo, y la segunda es su corrección:

```yaml
      # Bad example: the title becomes a part of the script.
      - name: Check the title
        run: echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

```yaml
      # Fixed: the script never changes, and the title is only a value.
      - name: Check the title
        env:
          TITLE: ${{ github.event.pull_request.title }}
        run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

Puedes ver la diferencia en tu equipo con un título inofensivo. Guarda esto como `title.sh`, fuera del repositorio, y ejecuta `bash title.sh`. En Windows, usa Git Bash, que viene con Git:

```bash
title='fix: typo"; echo "This line was a command'

# Bad: the text becomes a part of the script.
bash -c 'echo "Title: '"$title"'"'

# Good: the script is fixed, and the text is only a value.
TITLE="$title" bash -c 'echo "Title: $TITLE"'
```

## Resultados esperados

La salida real en Linux:

```text
Title: fix: typo
This line was a command
Title: fix: typo"; echo "This line was a command
```

En la forma mala, la comilla dentro del título cerró el texto, y el resto se ejecutó como un segundo comando. En la forma buena, se imprimen los mismos caracteres. Lo mismo ocurrió en act, con un evento de pull request que tenía ese título: el paso malo ejecutó dos comandos, y el corregido mostró el título completo.

## Errores comunes

Poner comillas alrededor de `${{ }}` y sentirse seguro: el texto trae su propia comilla. Escribir `${{ env.TITLE }}` dentro de `run`: también se reemplaza antes del shell, así que nada cambió. Usar `$TITLE` sin comillas: no se convierte en comando, pero se corta en los espacios, y `*` se convierte en una lista de archivos.

## Seguridad

El texto inyectado tiene todo lo que tiene el paso: el token, los secretos del job y su disco. La corrección cierra la puerta, y tener pocos permisos reduce el daño si olvidas una. actionlint y el verificador de esta guía encuentran las fuentes más conocidas, pero no todas. La página de GitHub sobre [inyección de scripts](https://docs.github.com/en/actions/concepts/security/script-injections) enumera más.

## Actividad guiada

El equipo exige la comprobación del título en `practice/m04/script-injection/start/title.yml`. El archivo es un mal ejemplo. En la carpeta de la guía:

```bash
python practice/check.py m04/script-injection
```

```text
Checking practice/m04/script-injection/start/title.yml
problem: permission not needed: contents: read
problem: job title, step 1: text from outside inside the command: github.head_ref
problem: job title, step 2: text from outside inside the command: github.event.pull_request.title
problem: jobs.title.steps.0.env.BRANCH: expected ${{ github.head_ref }}, found (nothing)
problem: jobs.title.steps.0.run: expected echo "Branch - $BRANCH", found echo "Branch - ${{ github.head_ref }}"
problem: jobs.title.steps.1.env.TITLE: expected ${{ github.event.pull_request.title }}, found (nothing)
problem: jobs.title.steps.1.run: expected echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):.", found echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
Result: 7 problem(s).
```

1. Un pull request tiene este título: `anything"; echo "fix: ok`. Escribe el script que recibe el shell en el archivo malo. ¿La comprobación pasa?
2. Repara el archivo. ¿Qué dice ahora la comprobación sobre el mismo título?
3. ¿Cuáles de estos necesitan `env` en un `run`: `github.sha`, `github.head_ref`, una entrada con `type: choice`, una entrada con `type: string`, el mensaje del último commit?

Compara con la [respuesta](../answers/README.es.md#inyección-de-script).

## Resumen

`${{ }}` dentro de `run` escribe el script; no pasa un valor. Para cualquier texto que otra persona pueda elegir, usa `env` y después `"$NOMBRE"`, con comillas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Secretos](../secrets/README.es.md) · [Siguiente: Pull requests de forks](../pull-requests-from-forks/README.es.md)
