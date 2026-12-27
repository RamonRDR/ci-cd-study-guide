# Reejecuciones y checks inestables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir cuándo volver a ejecutar y tratar un check inestable sin ocultarlo

## Prerrequisitos

[Funciona localmente, falla en CI](../works-locally-fails-in-ci/README.es.md). Las causas de una prueba inestable y cómo repararla están en la [guía de Pruebas](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/flaky-tests/README.md).

## Conceptos

GitHub te deja volver a ejecutar todos los jobs, uno o solo los que fallaron. Las [reglas](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), en diciembre de 2026:

- **Lo que queda:** el commit, la rama o etiqueta, el número de la ejecución y los permisos de quien inició la primera.
- **Lo que cambia:** la máquina es nueva, y el número del intento aumenta. Los intentos anteriores siguen en la página.
- **Solo los fallidos:** los jobs que dependen de ellos también se ejecutan. Los demás conservan sus outputs.
- **Límites:** 30 días después de la primera ejecución, y 50 veces.

Entonces volver a ejecutar es un experimento: mismo commit, otra máquina y otro momento. Antes de pulsar el botón, escribe lo que esperas:

| El log dice | ¿Volver a ejecutar? |
|---|---|
| Falló una descarga, un servicio externo no estaba disponible | Sí, una vez. Si se repite, no es mala suerte |
| Una prueba comparó dos valores y son diferentes | No. Primero lee qué valores |
| Verde en el segundo intento, con el mismo commit | Demuestra que el check es inestable, no que el código esté bien |

## Ejemplos

Python guarda un conjunto (`set`) de textos en un orden que puede cambiar cada vez que el programa inicia. En `stockline-practice`, en una rama nueva, guarda este mal ejemplo como `tests/test_order.py`:

```python
# Bad example: a set has no fixed order.
import unittest


class OrderTests(unittest.TestCase):
    def test_first_code(self):
        codes = {"BOLT-M8", "NUT-M8"}
        self.assertEqual(list(codes)[0], "BOLT-M8")
```

Un resultado no dice nada sobre una prueba inestable. Ejecútala diez veces y mira los códigos de salida:

```bash
python -c "import subprocess, sys; print([subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_order.py'], capture_output=True).returncode for _ in range(10)])"
```

## Resultados esperados

Dos mediciones en un equipo Linux. Las tuyas serán diferentes:

```text
[0, 1, 1, 0, 1, 0, 0, 0, 1, 0]
[1, 1, 0, 0, 0, 1, 1, 0, 1, 0]
```

Cerca de la mitad falla, sin ningún cambio en el código. La variable `PYTHONHASHSEED` elige el orden. Con el valor 7, las diez fallaron. En Bash, pon `PYTHONHASHSEED=7` antes del comando; en PowerShell, ejecuta antes `$env:PYTHONHASHSEED = "7"`. Ahora el fallo se repite cuando quieres, y puedes repararlo: `sorted(codes)[0]` siempre da el mismo primer código.

## Errores comunes

Pulsar el botón hasta que quede verde e integrar el cambio: la siguiente persona recibe el mismo problema. Volver a ejecutar para probar una corrección: el intento usa el commit antiguo. Volver a ejecutar todos los jobs cuando falló uno: repite trabajo que ya tiene resultado.

## Seguridad

Un check inestable que todos aprendieron a ignorar también oculta un fallo real, e incluso un ataque, entre los demás. Si no puedes repararlo hoy, abre una issue con el log, una persona responsable y una fecha. Si debes quitarlo de los checks obligatorios, hazlo en un pull request que diga qué protección se perdió.

## Actividad guiada

Para "resolver" la prueba inestable, alguien escribió `practice/m08/reruns-and-flaky-checks/start/tests.yml`, que lo intenta hasta tres veces. En la carpeta de la guía:

```bash
python practice/check.py m08/reruns-and-flaky-checks
```

```text
Checking practice/m08/reruns-and-flaky-checks/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.steps.2.if: expected github.run_attempt > 1, found (nothing)
problem: jobs.test.steps.3.env.PYTHONHASHSEED: expected ${{ github.run_number }}, found (nothing)
Result: 3 problem(s).
```

1. Una prueba falla la mitad de las veces. ¿Con qué frecuencia termina en rojo este archivo? ¿Qué ve una persona cuando el primer intento falla y el segundo pasa?
2. `github.run_number` es nuevo en cada ejecución y queda igual al volver a ejecutar. `github.run_attempt` aumenta en cada nuevo intento. ¿Por qué el orden usa el primero y no el segundo?
3. Repara el archivo: un intento, el orden elegido por el número de la ejecución y mostrado en el log, y un paso antes de las pruebas, solo desde el segundo intento, que escribe una advertencia.

Compara con la [respuesta](../answers/README.es.md#reejecuciones-y-checks-inestables) y borra la rama.

## Resumen

Vuelve a ejecutar cuando el log señala algo externo, una vez, y escribe lo que esperas. Dos resultados para un commit son un hallazgo: mídelo, fija lo que cambia entre los intentos y dale una persona responsable a la reparación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Funciona localmente, falla en CI](../works-locally-fails-in-ci/README.es.md) · [Siguiente: Actions compuestas](../composite-actions/README.es.md)
