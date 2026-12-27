# Revisar un workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar un workflow por su evento, permisos, versiones, límite de tiempo y resultado

## Prerrequisitos

[Resúmenes y anotaciones](../summaries-and-annotations/README.es.md).

## Conceptos

Las herramientas encuentran una clave mal escrita. No saben qué quiere tu equipo, así que una persona todavía tiene que leer. Un orden fijo te ayuda a no detenerte en el primer detalle pequeño:

| Mira | Pregunta |
|---|---|
| 1. Evento | ¿Se inicia cuando debe, y antes del merge? |
| 2. Permisos | ¿Cada job tiene solo lo que usa? |
| 3. Versiones | ¿Las actions están fijadas por SHA? ¿Qué imagen y qué versión del lenguaje? |
| 4. Límite de tiempo | ¿Todos los jobs tienen uno? |
| 5. Resultado | Si el trabajo falla, ¿se pone rojo? ¿Una persona puede encontrar la causa? |

La última pregunta es la más valiosa. Un workflow rojo recibe atención; un workflow verde por el motivo equivocado puede quedar así durante años.

Un comentario útil tiene tres partes: el lugar, el efecto y una propuesta. Separa lo que debe cambiar antes del merge de lo que es solo una sugerencia.

## Ejemplos

Una persona del equipo envía este fragmento, en un workflow cuyo único job ejecuta las pruebas:

```yaml
# Bad example: the job only runs the tests.
permissions:
  contents: write
```

Compara dos comentarios sobre él:

- Débil: "Los permisos están mal."
- Útil: "En `permissions`, `contents: write` permite que este job cambie el código del repositorio. El job solo ejecuta pruebas, así que una action con un problema podría enviar un commit sin ningún beneficio para nosotros. Usa `contents: read`, por favor. Esto debería cambiar antes del merge."

## Resultados esperados

Quien escribe el comentario útil recibe un cambio pequeño y deja un motivo que sirve también para el próximo archivo:

```yaml
permissions:
  contents: read
```

Este ejemplo se leyó, no se ejecutó. Una ejecución no mostraría la diferencia: con `write`, las pruebas también quedan verdes. Por eso los permisos los lee una persona.

## Errores comunes

Comentar diez detalles sobre nombres y no ver un `write-all`: empieza por el evento y los permisos. Aprobar porque los checks están verdes: aquí el check es justamente lo que se revisa. Confiar en el comentario junto a un SHA: es solo texto, así que compáralo con `git ls-remote`.

## Seguridad

Un pull request que cambia un workflow pide más cuidado que uno que cambia una página de texto, porque el archivo nuevo puede ejecutarse antes de que alguien lo apruebe. Lee el cambio antes de permitir una ejecución de una persona que no conoces.

## Actividad guiada

Revisa `practice/m01/reviewing-a-workflow/start/checks.yml` como si llegara en un pull request. El equipo quiere un job que pruebe cada pull request y cada cambio en `main`, con Python 3.12 y un resultado corto en el resumen.

1. Sin el verificador, recorre las cinco filas de la tabla y escribe lo que encuentres.
2. Escribe un comentario útil para los tres hallazgos que consideres más graves.
3. Ahora pregunta al verificador. ¿Cuáles de sus líneas no habías visto?

```bash
python practice/check.py m01/reviewing-a-workflow
```

```text
Checking practice/m01/reviewing-a-workflow/start/checks.yml
problem: missing trigger: pull_request
problem: permission not needed: write-all
problem: job test: no timeout-minutes
problem: job test, step 1: action without a full commit SHA: actions/checkout@main
problem: job report: no timeout-minutes
problem: on.push.branches: expected ["main"], found (nothing)
problem: jobs.test.runs-on: expected ubuntu-latest, found ubuntu-22.04
problem: jobs.test.steps.1.with.python-version: expected 3.12, found 3.x
problem: jobs.test.steps.2.shell: expected bash, found (nothing)
problem: jobs.test.steps.3.run: expected tail -n 3 result.txt >> "$GITHUB_STEP_SUMMARY", found (nothing)
Result: 10 problem(s).
```

4. El archivo tiene un error más, que el verificador no ve. Encuéntralo.
5. Repara todo.

Compara con la [respuesta](../answers/README.es.md#revisar-un-workflow).

## Resumen

Lee en un orden fijo: evento, permisos, versiones, límite de tiempo y resultado. Di dónde, qué ocurre y qué hacer en su lugar. Las herramientas ayudan, pero un resultado verde y un comentario en el archivo no demuestran nada por sí solos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Resúmenes y anotaciones](../summaries-and-annotations/README.es.md)
