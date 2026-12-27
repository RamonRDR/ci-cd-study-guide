# Steps y shells

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir steps que se detienen en el primer error en Ubuntu y en Windows

## Prerrequisitos

[Jobs y runners](../jobs-and-runners/README.es.md). En Windows también necesitas Git Bash, que viene con Git.

## Conceptos

Cada `run` es un pequeño script que se entrega a un shell nuevo. El paso se pone rojo solo si ese shell termina con un código distinto de cero. Así que la pregunta importante es: cuando falla una línea del medio, ¿el shell se detiene? [Depende del shell](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell):

| Shell | Dónde | Falla una línea del medio | Un fallo antes de una tubería |
|---|---|---|---|
| Nada escrito (`bash -e`) | Por defecto en Ubuntu | Se detiene, rojo | Perdido, continúa |
| `shell: bash` | Ubuntu y Windows | Se detiene, rojo | Se detiene, rojo |
| `pwsh` | Por defecto en Windows | Un programa como `python`: continúa | Continúa |

Las dos primeras filas parecen iguales y no lo son. Cuando escribes `shell: bash`, GitHub también activa `pipefail`: una cadena de comandos unidos por `|` falla si falla cualquiera de ellos. Sin eso, solo cuenta el último comando de la cadena.

En PowerShell, un error del propio PowerShell detiene el paso. Un programa que termina con un código distinto de cero no lo detiene, y el paso toma el código del último programa. Dos formas de resolverlo: un programa en cada paso, o `shell: bash`.

## Ejemplos

Puedes ver la diferencia en tu equipo. La carpeta `test` no existe, así que el primer comando falla. Ejecuta cada línea en Bash, en la carpeta `stockline`:

```bash
bash -e -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
bash -e -o pipefail -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
```

Y este es un paso para Windows, escrito sin un shell:

```yaml
# Bad example: on Windows, the failure of the first line is lost.
      - name: Tests and version
        run: |
          python -m unittest discover -s test
          python -m app.server --version
```

## Resultados esperados

Las dos líneas de Bash, en un equipo Linux, con el mensaje de error largo abreviado:

```text
ImportError: Start directory is not importable: 'test'
next line
0
ImportError: Start directory is not importable: 'test'
1
```

La primera quedaría verde. Para el paso de Windows, los mismos dos comandos se ejecutaron en PowerShell 7 en Linux, con las líneas que GitHub añade al script:

```text
ImportError: Start directory is not importable: 'test'
stockline 0.1.0
code 0
```

No se ejecutó ninguna prueba, apareció la versión, y el paso quedaría verde.

## Errores comunes

Definir una variable en un paso y leerla en el siguiente: cada `run` es un shell nuevo. Cambiar de carpeta con `cd` y esperar que el siguiente paso esté ahí: usa `working-directory`. Creer que `shell: bash` solo repite el valor por defecto de Ubuntu: también añade `pipefail`.

## Seguridad

Nunca pegues en `run` un texto que otra persona controla, como el título de un pull request: el shell lo leería como un comando. Un módulo posterior muestra la forma segura, mediante una variable.

## Actividad guiada

El archivo `practice/m01/steps-and-shells/start/shells.yml` tiene un job en Ubuntu y otro en Windows. Supón que falla una prueba de Stockline. Antes de ejecutar nada, escribe el color de cada job. Después pregunta al verificador:

```bash
python practice/check.py m01/steps-and-shells
```

```text
Checking practice/m01/steps-and-shells/start/shells.yml
problem: defaults.run.shell: expected bash, found (nothing)
problem: jobs.windows.steps.2.shell: expected (nothing), found cmd
Result: 2 problem(s).
```

La primera línea pide este bloque en el nivel del workflow, que elige el shell de cada `run`:

```yaml
defaults:
  run:
    shell: bash
```

Las posiciones en los mensajes empiezan en 0, así que `steps.2` es el tercer paso. Repara el archivo y explica por qué el bloque solo no resuelve el job de Windows. Compara con la [respuesta](../answers/README.es.md#steps-y-shells).

## Resumen

Un paso verde significa que su shell terminó con cero, no que cada línea funcionó. `shell: bash` se detiene en el primer error y dentro de las tuberías, en ambos sistemas. En PowerShell, da a cada programa su propio paso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Jobs y runners](../jobs-and-runners/README.es.md) · [Siguiente: Usar actions](../using-actions/README.es.md)
