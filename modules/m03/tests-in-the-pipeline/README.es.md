# Pruebas en el pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar el mismo comando de pruebas localmente y en el pipeline, y leer un resultado sin ambigüedad

## Prerrequisitos

[Funciones de estado y limpieza](../../m02/status-functions-and-cleanup/README.es.md), y el repositorio de práctica con el workflow `tests.yml`.

## Conceptos

El pipeline solo lee el código de salida del comando de pruebas. Así que la primera pregunta no es "¿está verde?", sino "¿qué significa verde para este comando?". Con `unittest` y Python 3.12, estos son los casos:

| Qué ocurrió | Última línea | Código de salida |
|---|---|---|
| Todas las pruebas pasaron | `OK` | 0 |
| Una prueba falló | `FAILED (failures=1)` | 1 |
| No se encontró ninguna prueba | `NO TESTS RAN` | 5 |
| Las 9 pruebas se omitieron | `OK (skipped=9)` | 0 |

El tercer caso depende de la versión: Python 3.11 dice `OK` y devuelve 0 cuando no encuentra nada. El cuarto queda verde en cualquier versión. Por eso lees dos cosas: el color y la cantidad de pruebas que se ejecutaron.

Los avisos son otro caso silencioso. Una llamada que un Python futuro va a eliminar todavía funciona hoy y solo muestra una línea que nadie lee. La opción `-W error` convierte el aviso en error, así lo corriges antes de la actualización.

## Ejemplos

Este módulo usa el proyecto Stockline completo, en la versión 0.2.0: ahora también las pruebas con PostgreSQL, las listas de paquetes y la configuración de Ruff. Copia todo sobre el tuyo, desde la carpeta que contiene los dos repositorios. En Bash:

```bash
cp -R ci-cd-study-guide/stockline/. stockline-practice
```

En PowerShell:

```powershell
Copy-Item -Recurse -Force ci-cd-study-guide/stockline/* stockline-practice
```

En `stockline-practice`, cambia el último paso del job `test`, en `.github/workflows/tests.yml`:

```yaml
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

Ejecuta primero la misma línea en tu equipo. Después haz el commit de todo en una rama nueva, haz el push y abre un pull request.

## Resultados esperados

El comando da las mismas líneas en un equipo Linux y en el job, ejecutado aquí con act, un programa que imita GitHub Actions. Solo cambia el tiempo:

```text
Ran 9 tests in 1.071s

OK
```

Léelo como "se ejecutaron nueve pruebas y ninguna falló". Si mañana dice ocho y nadie quitó una prueba, el verde está mal.

## Errores comunes

Usar un comando en tu equipo y otro en el workflow: cuando los resultados difieren, no sabes a cuál creer. Escribir solo `python -m unittest`: desde la raíz de Stockline no encuentra nada. Juntar varios comandos de prueba en un paso: el log los mezcla y es más difícil ver cuál falló.

## Seguridad

Las pruebas ejecutan código de la rama, con el acceso del job. Mantén `contents: read` y nunca uses datos reales en una prueba: sus valores aparecen en un log público cuando falla.

## Actividad guiada

En `stockline-practice`, antes de ejecutar cada comando, escribe cuántas pruebas se ejecutarán y el código de salida. Después comprueba con `echo $?` en Bash o `$LASTEXITCODE` en PowerShell:

```bash
python -m unittest discover -s tests -p "*_test.py"
python -m unittest discover -s tests -k simultaneous
python -m unittest discover -s tests_postgres
python -m unittest
```

¿Cuál de ellos es el más peligroso en un pipeline, y por qué? Compara con la [respuesta](../answers/README.es.md#pruebas-en-el-pipeline).

## Resumen

Usa el mismo comando en los dos lugares, convierte los avisos en errores y lee la cantidad de pruebas junto con el color. Una ejecución verde con menos pruebas no es un éxito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Lint y formato](../linting-and-formatting/README.es.md)
