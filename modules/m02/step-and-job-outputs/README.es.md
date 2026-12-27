# Outputs de steps y jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Pasar un valor pequeño de un step a otro y de un job a otro

## Prerrequisitos

[Expresiones y condiciones](../expressions-and-conditions/README.es.md).

## Conceptos

Cada paso empieza un shell nuevo, y cada job empieza en una máquina nueva. Un valor calculado en uno de ellos se pierde al final, salvo que lo entregues. Un output es un texto pequeño con nombre que un paso o un job entrega a los que vienen después.

Un valor va de un job a otro en cuatro movimientos. Si falta uno, quien lee recibe un texto vacío:

1. El paso tiene un `id` y escribe una línea `name=value` al final del archivo cuya ruta está en `GITHUB_OUTPUT`.
2. El job lo publica en su clave `outputs`, leyendo `steps.ID.outputs.NAME`.
3. El otro job declara `needs`, así que espera y puede ver al primero.
4. Lee `needs.JOB.outputs.NAME`.

Entre dos pasos del mismo job bastan el movimiento 1 y `steps.ID.outputs.NAME`. En diciembre de 2026, los outputs de un job pueden tener [hasta 1 MB](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs). En la práctica, úsalos para un nombre, un número o un sí y no. Los archivos viajan como artefactos, que verás al final de este módulo.

## Ejemplos

El primer job forma un nombre a partir del commit, y el segundo lo usa:

```yaml
name: Label
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  label:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      name: ${{ steps.make.outputs.name }}
    steps:
      - name: Make the name
        id: make
        run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
      - name: Read it in the same job
        env:
          NAME: ${{ steps.make.outputs.name }}
        run: echo "same job, $NAME"

  use:
    needs: label
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Read it in another job
        env:
          NAME: ${{ needs.label.outputs.name }}
        run: echo "other job, $NAME"
```

`${GITHUB_SHA::7}` es la forma de Bash para los siete primeros caracteres del commit. En un paso con PowerShell, la línea que escribe un output queda así:

```powershell
"name=stockline-$($env:GITHUB_SHA.Substring(0, 7))" >> $env:GITHUB_OUTPUT
```

## Resultados esperados

Con act, los dos jobs muestran el mismo nombre. Los caracteres del final dependen de tu commit:

```text
same job, stockline-92c5a33
other job, stockline-92c5a33
```

La línea de PowerShell se ejecutó aparte, con PowerShell 7 en Linux, y escribió el mismo texto.

## Errores comunes

Imprimir el valor y esperar que viaje: `echo` sin `>> "$GITHUB_OUTPUT"` solo escribe en el log. Escribir con un solo `>`: borra lo que el paso ya había escrito. Leer `steps` de otro job: un job solo ve sus propios pasos. Copiar `::set-output` de un tutorial antiguo: GitHub marcó ese comando como obsoleto en 2022.

## Seguridad

Nunca uses un output para llevar una contraseña. GitHub descarta un output de job que parece contener un secreto, con el aviso "Skip output", pero solo reconoce los secretos que conoce. El otro job debe recibir el secreto por su cuenta.

## Actividad guiada

`practice/m02/step-and-job-outputs/start/count.yml` debería contar las pruebas de Stockline en un job y mostrar el número en otro. Tres de los cuatro movimientos están rotos. Lee el archivo y predice el texto que imprime el job `report` y el color de la ejecución. Después:

```bash
python practice/check.py m02/step-and-job-outputs
```

```text
Checking practice/m02/step-and-job-outputs/start/count.yml
problem: missing command: echo "total=$total" >> "$GITHUB_OUTPUT"
problem: jobs.count.steps.1.id: expected tests, found (nothing)
problem: jobs.report.needs: expected count, found (nothing)
problem: jobs.report.steps.0.env.TOTAL: expected ${{ needs.count.outputs.total }}, found ${{ steps.tests.outputs.total }}
Result: 4 problem(s).
```

Di a qué movimiento pertenece cada problema, repara el archivo y compara con la [respuesta](../answers/README.es.md#outputs-de-steps-y-jobs).

## Resumen

Un paso escribe en `GITHUB_OUTPUT` y tiene un `id`, el job publica el valor, el otro job declara `needs` y lo lee. Mantén los outputs pequeños y nunca secretos. Un valor vacío suele significar que falta uno de los cuatro movimientos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Expresiones y condiciones](../expressions-and-conditions/README.es.md) · [Siguiente: Dependencias entre jobs](../job-dependencies/README.es.md)
