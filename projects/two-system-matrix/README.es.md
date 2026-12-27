# Two-System Matrix

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Demostrar que Stockline funciona en Ubuntu y Windows sin repetir el job.

**Nivel:** Junior · **Tiempo:** 2-3 horas · **Antes:** [Matriz de ejecuciones](../../modules/m02/matrix-builds/README.es.md)

## Contexto

El taller tiene dos tipos de máquina: el servidor es Linux, y las tres computadoras del mostrador son Windows. El equipo copió el job de Linux, cambió el runner y lo llamó `windows`. Desde entonces la copia está en rojo, y la gente aprendió a ignorarla.

El paso en rojo es "Record one delivery in a file", y su última línea es esta. La produjimos en Linux, con una carpeta que no existe, porque aquí no tenemos una máquina Windows:

```text
sqlite3.OperationalError: unable to open database file
```

El próximo año quieren probar Python 3.13 y 3.14. El mostrador imprime etiquetas con un programa cuyo proveedor da soporte a Windows solo hasta Python 3.13.

## Requisitos

1. Un job, `tests`, corre en `ubuntu-latest` y `windows-latest` con Python 3.12, 3.13 y 3.14. Ningún paso se escribe dos veces.
2. Windows con Python 3.14 no corre, y el archivo muestra que es una decisión.
3. Una falla en una combinación deja terminar a las demás.
4. Cada combinación ejecuta todas las pruebas y registra una entrega en un archivo de base de datos. Descubre por qué falla la ruta actual, y usa una carpeta que GitHub promete en todos los sistemas.
5. Un segundo job, `systems`, da una sola respuesta para toda la matriz, también cuando falla una combinación. Solo el éxito de todas es un éxito.
6. Las dos copias ya no son iguales. En el pull request, di qué había dejado de probar una de ellas.

## Inicio

Lee [systems.yml](../../practice/m09/two-system-matrix/start/systems.yml) y compara los dos jobs línea por línea, antes de borrar uno. Después pregúntale a Python cómo lee Windows la ruta. Esto funciona en cualquier sistema:

```bash
python -c "from pathlib import PureWindowsPath as P; print(P('D:/work') / '/tmp/systems.db')"
```

Conserva los cuatro pasos en su orden. El archivo de la base es `systems.db`, y el segundo job tiene un paso, que recibe el resultado en la variable `RESULT`. Las condiciones que necesitas están en [Matriz de ejecuciones](../../modules/m02/matrix-builds/README.es.md) y [Funciones de estado y limpieza](../../modules/m02/status-functions-and-cleanup/README.es.md). El archivo va en `.github/workflows/systems.yml` de tu repositorio de práctica, por pull request.

## Qué ve el verificador

```bash
python practice/check.py m09/two-system-matrix
```

Lee la matriz, la combinación excluida, la ruta, los comandos y el texto exacto de los dos jobs. El archivo inicial da 12 problemas, y la mayoría solo dice que algo todavía no existe.

No puede demostrar que Stockline funciona en Windows. Solo la ejecución de tu pull request lo hace: abre un job de Windows y lee su log. Superar el verificador no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Matriz | Hay pasos repetidos, o un valor no se usa | Cinco combinaciones, y el log demuestra cada una | La excluida tiene su motivo y una fecha para revisarla |
| Diagnóstico de la ruta | El paso se quitó o se limitó a Linux | La ruta funciona en los dos sistemas | Explica qué carpeta buscó Windows |
| Resultado | Puede quedar en verde o desaparecer tras una falla | Un nombre, en rojo cuando alguna combinación no es un éxito | El pull request muestra un ejemplo en rojo |
| Explicación | Dice solo "arreglé Windows" | Dice qué había dejado de probar la copia | Dice cómo la nueva forma evita que vuelva a pasar |

## Extensiones

1. El proveedor anuncia soporte para Python 3.14 en Windows. ¿Qué cambia en el archivo, y en qué orden lo haces?
2. El equipo quiere ejecutar Windows solo en `main`, para tener respuesta antes en los pull requests. ¿Qué se gana y qué se pierde?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: First Stockline Pipeline](../first-stockline-pipeline/README.es.md) · [Siguiente: Broken Workflow Repair](../broken-workflow-repair/README.es.md)
