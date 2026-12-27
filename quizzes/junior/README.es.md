# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escribe tus respuestas antes de abrir la página de respuestas. Compáralas de forma exacta: una letra, verdadero o falso, o el texto.

## Pregunta 1

Un paso ejecuta solo el comando de abajo. Esa opción no existe, así que el programa muestra `usage: stockline [--version]` y termina con código 2. ¿Qué muestra el pipeline?

```bash
python -m app.server --versions
```

- **A.** Un paso verde, porque el programa solo mostró una ayuda
- **B.** Una advertencia, porque solo el código 1 significa fallo
- **C.** Un paso rojo, porque el código de salida no es cero
- **D.** Un paso verde, salvo que otro comando lea el mensaje

## Pregunta 2

Cada cambio que entra en `main` se prueba, se empaqueta una vez y se inicia en un entorno de prueba con el pipeline. Después, la persona de guardia presiona un botón, y el mismo paquete va a producción. ¿Qué cambio convertiría esto en despliegue continuo?

- **A.** Quitar el botón, para que cada cambio aprobado vaya a producción
- **B.** Construir un paquete nuevo para producción después del botón
- **C.** Ejecutar las mismas pruebas en toda rama, no solo en `main`
- **D.** Dejar que el pipeline presione el botón una vez al día, a hora fija

## Pregunta 3

Ejecutaste actionlint, el verificador de la guía y cada comando del workflow en tu máquina, y todo estaba bien. ¿Qué problema todavía puede aparecer solo en GitHub?

- **A.** Una clave de un job está escrita con una letra menos
- **B.** Un job no tiene límite de tiempo y podría durar horas
- **C.** El comando de prueba apunta a una carpeta que no existe
- **D.** El token del job no tiene permiso para uno de los pasos

## Pregunta 4

Un workflow tiene los eventos de abajo. En el mismo repositorio, envías la rama nueva `add-report`, abres un pull request de ella hacia `main` y después envías un commit más a `add-report`. ¿Cuántas ejecuciones de este workflow empiezan?

```yaml
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
```

- **A.** Cuatro: cada envío inicia una, y cada cambio del pull request también
- **B.** Dos: una por el pull request y una por el commit posterior
- **C.** Una: el commit posterior solo actualiza la ejecución que existe
- **D.** Ninguna: `add-report` no está en ninguno de los dos filtros

## Pregunta 5

El primer paso de un job instala un programa en una carpeta del `PATH`. El segundo paso del mismo job es un shell nuevo, pero puede usar ese programa sin instalarlo de nuevo.

- Verdadero
- Falso

## Pregunta 6

Alguien del equipo fijó el checkout como en el archivo de abajo y dice que es seguro, porque el comentario tiene la versión. ¿Cuál es el problema?

```yaml
name: Version
on:
  pull_request:
permissions:
  contents: read
jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m app.server --version
```

- **A.** El job no declara `permissions`, así que puede escribir
- **B.** `persist-credentials: false` impide la descarga del código
- **C.** El job no tiene `needs`, así que puede empezar antes del checkout
- **D.** El commit después de `@` está acortado, y debe estar completo

## Pregunta 7

¿Cuántos jobs crea esta matriz? Escribe solo el número.

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13", "3.14"]
    exclude:
      - os: windows-latest
        python: "3.14"
```

## Pregunta 8

El job tiene un límite de 10 minutos. El programa que llama `Ask the warehouse` nunca responde. ¿Qué pasa?

```yaml
steps:
  - name: Ask the warehouse
    timeout-minutes: 2
    run: ./ask-warehouse.sh > answer.log
  - name: Use the answer
    run: ./use-answer.sh
  - name: Show the log
    if: failure()
    run: cat answer.log
```

- **A.** Después de 10 minutos el job se detiene, y solo entonces el paso cuenta como fallo
- **B.** Después de 2 minutos el paso queda atrás, y `Use the answer` se ejecuta
- **C.** Después de 2 minutos el paso falla, `Show the log` se ejecuta, y el job queda rojo
- **D.** Después de 2 minutos el job entero se detiene, y `Show the log` no se ejecuta

## Pregunta 9

Un paso ejecuta el programa de abajo. Como 5 es mayor que 4, la primera prueba deja el paso en rojo.

```python
import unittest


class LimitTests(unittest.TestCase):
    def test_units_are_below_the_limit(self):
        5 <= 4

    def test_total(self):
        self.assertEqual(2 + 2, 4)


unittest.main()
```

- Verdadero
- Falso

## Pregunta 10

Un job está verde, pero hoy tardó un minuto más que ayer. El log dice que no se encontró la caché de pip, y después todos los paquetes se descargaron e instalaron con sus hashes. Nadie cambió el código. ¿Qué haces?

- **A.** Nada: el resultado es bueno, y la próxima ejecución debería volver a ser rápida
- **B.** Ejecutarlo de nuevo hasta encontrar la caché, porque este verde no es confiable
- **C.** Hacer que el job falle sin la caché, para que nadie espere por sorpresa
- **D.** Omitir la instalación cuando falte la caché, para ahorrar el minuto

## Pregunta 11

Un workflow tiene `contents: read` como permiso general. Un job nuevo, `comment`, escribe un comentario en el pull request y no usa el código. ¿Qué añades?

- **A.** `pull-requests: write` al principio, para que todos los jobs sean iguales
- **B.** `pull-requests: write`, solo en el job `comment`
- **C.** `contents: write` en el job, porque un comentario es contenido
- **D.** `write-all` en el job, hasta que sepas qué usa

## Pregunta 12

El programa compara checksums SHA-256. Escribe la línea que muestra.

```python
from hashlib import sha256
from pathlib import Path

one, two = Path("report.txt"), Path("copy-of-report.txt")
one.write_bytes(b"10 units")
two.write_bytes(one.read_bytes())
first = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
two.write_bytes(b"10 units\n")
second = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
print(first, second)
```

---

[Guía](../../docs/localized/README.es.md) · [Respuestas](../../quizzes/junior/answers/README.es.md)
