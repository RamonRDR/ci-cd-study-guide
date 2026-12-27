# Funciona localmente, falla en CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar dos entornos hasta encontrar la diferencia que explica un fallo

## Prerrequisitos

[Leer una ejecución fallida](../reading-a-failed-run/README.es.md). La guía de Terminal tiene [un método general de diagnóstico](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.md), si quieres más práctica.

## Conceptos

"En mi equipo funciona" es verdad y es útil: el mismo código da dos resultados, así que la causa está en algo que no es el código. El trabajo es encontrar qué diferencia importa. No adivines; compara en un orden que va de lo barato a lo caro:

| Compara | Sorpresa típica |
|---|---|
| El commit y el comando | La ejecución probó otro commit, o el comando tiene otras opciones |
| Los archivos | Un archivo existe solo en tu equipo, porque Git lo ignora o nadie lo agregó |
| Los nombres | `Stock.py` y `stock.py` son lo mismo en Windows y dos archivos en Linux |
| Las versiones | Otro Python, otro paquete, otra imagen |
| El entorno | Zona horaria, una variable que definiste hace meses, el shell |
| Lo que está fuera | La red, un servicio que solo te responde a ti, el orden de los archivos o de las pruebas |

Una diferencia es una sospechosa, no una causa. Se convierte en la causa cuando cambias solo esa en tu equipo y ves el mismo fallo.

## Ejemplos

La prueba más barata es una copia limpia. El `git clone` de una carpeta local trae solo lo que está en un commit, como hace el runner. En `stockline-practice`, en una rama nueva, crea `tests/samples/monday.log` con esta línea:

```text
{"sku": "BOLT-M8", "change": 10}
```

Después crea `tests/test_samples.py`:

```python
import json
import unittest
from pathlib import Path

from app.stock import check_movement

SAMPLES = Path(__file__).parent / "samples"


class SampleTests(unittest.TestCase):
    def test_monday(self):
        line = (SAMPLES / "monday.log").read_text(encoding="utf-8")
        self.assertEqual(check_movement(json.loads(line)), ("BOLT-M8", 10))
```

Haz el commit local, sin push, y ejecuta las pruebas en los dos lugares:

```bash
git add tests
git commit -m "test: read a sample"
python -W error -m unittest discover -s tests
git clone . ../clean-copy
cd ../clean-copy
python -W error -m unittest discover -s tests
```

## Resultados esperados

En un equipo Linux, la primera ejecución pasa. La copia limpia falla, y act falló de la misma manera con el job `test`:

```text
Ran 10 tests in 1.150s
OK
```

```text
FileNotFoundError: [Errno 2] No such file or directory: '.../clean-copy/tests/samples/monday.log'
Ran 10 tests in 1.058s
FAILED (errors=1)
```

`git status` estaba limpio, y esa es la trampa. De vuelta en el repositorio de práctica, pregunta a Git por qué el archivo no fue:

```bash
git check-ignore -v tests/samples/monday.log
```

```text
.gitignore:60:*.log	tests/samples/monday.log
```

La línea 60 de `.gitignore` deja fuera todos los `.log`. La reparación más simple es otro nombre, `monday.json`. Borra la copia y la rama al final.

## Errores comunes

Cambiar tres cosas y hacer push para ver qué pasa: si queda verde, no sabes cuál era la causa. Agregar el archivo que falta con `git add --force` sin preguntar por qué se ignoraba: quizá sea porque tiene datos privados. Culpar al runner porque es "diferente": la diferencia tiene nombre.

## Seguridad

Para comparar entornos, muestra solo los valores que elegiste. Un comando que muestra todas las variables, como `env`, pone en un log público todo lo que el job recibió.

## Actividad guiada

Una persona del equipo, en Brasilia, escribió esta prueba. Pasa en su equipo y falla en el pipeline:

```python
import unittest
from datetime import datetime


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment).strftime("%Y-%m-%d")


class DayTests(unittest.TestCase):
    def test_last_delivery_of_the_day(self):
        # December 26, 2026, 22:30 in Brasilia.
        self.assertEqual(day_of(1798335000), "2026-12-26")
```

En los dos lugares, alguien ejecutó este comando, que tú también puedes probar:

```bash
python -c "import platform, sys, time; print(platform.system(), platform.python_version(), sys.getfilesystemencoding(), time.tzname[0])"
```

Estas son las respuestas reales, primero de un equipo con la hora de Brasilia y después de un job en act, con el fallo:

```text
Linux 3.13.18 utf-8 -03
Linux 3.12.3 utf-8 UTC
AssertionError: '2026-12-27' != '2026-12-26'
```

1. ¿Qué diferencias existen y cuál explica el mensaje?
2. ¿Cómo lo demuestras sin un push? Guarda la prueba como `tests/test_day.py`. El comando que cambia solo una diferencia funciona en Bash en Linux o macOS; en Windows, escríbelo y lee la respuesta.
3. Alguien propone poner la zona horaria de Brasilia en el workflow. ¿Qué seguiría mal?

Repara la función, compara con la [respuesta](../answers/README.es.md#funciona-localmente-falla-en-ci) y borra la prueba.

## Resumen

Empieza con una copia limpia del commit y después compara versiones y entorno. Cambia una diferencia a la vez, en tu equipo, hasta ver el mismo fallo. Después repara el código, no el lugar donde se ejecuta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer una ejecución fallida](../reading-a-failed-run/README.es.md) · [Siguiente: Reejecuciones y checks inestables](../reruns-and-flaky-checks/README.es.md)
