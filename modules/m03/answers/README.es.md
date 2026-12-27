# M03: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pruebas en el pipeline

Resultados con Python 3.12 en Linux:

1. Ninguna prueba y código 5. Los archivos se llaman `test_stock.py` y `test_server.py`, y el patrón pide nombres que terminan en `_test.py`.
2. Una prueba y código 0. La opción `-k` conserva solo las pruebas con esa palabra en el nombre.
3. Ninguna prueba y código 5, con el mensaje "set STOCKLINE_TEST_DB to the postgresql:// address of a test database". Estas pruebas necesitan una base de datos y se detienen en vez de omitirse. Una lección posterior les da una.
4. Ninguna prueba y código 5. La carpeta `tests` no tiene un archivo `__init__.py`, así que la búsqueda desde la raíz no entra en ella.

El segundo es el más peligroso. Los otros tres quedan en rojo, y alguien los mira. El segundo queda verde y dice `OK`, aunque ocho pruebas no se ejecutaron. Alguien puede añadir `-k` mientras arregla una prueba y olvidar quitarlo.

[Volver a la lección](../tests-in-the-pipeline/README.es.md)

## Lint y formato

Primera parte. `ruff check` encuentra el import que nadie usa, y `ruff format --check` encuentra los espacios dentro de los paréntesis. Cada uno termina con código 1. La salida, abreviada:

```text
F401 [*] `os` imported but unused
 --> app/report.py:1:8
Found 1 error.

unformatted: File would be reformatted
 --> app/report.py:4:11
1 file would be reformatted, 10 files already formatted
```

Segunda parte. `ruff check --fix` y `ruff format` corrigieron la copia en el runner y terminaron con código 0. La rama seguía con los dos problemas, y nadie recibió un aviso. Usa los dos comandos de la columna derecha.

El tercer problema es `pip install ruff`, sin versión. Cuando el archivo inicial se ejecutó con act el 27 de diciembre de 2026, instaló la 0.17.8, mientras el proyecto usa la 0.17.7. Ese día nada cambió; con la 0.16 habría cambiado. El archivo reparado está [aquí](../../../practice/m03/linting-and-formatting/answer/tests.yml).

[Volver a la lección](../linting-and-formatting/README.es.md)

## Instalar dependencias

1. Rechazado, con código 1. La versión existe, pero su archivo no es uno de los registrados. Un archivo que alguien cambiara en el camino daría el mismo mensaje. Abreviado:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
        Expected sha256 29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972
        Expected     or a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
             Got        d2d7d04a1ce6dab4f5b27316bea3b52585cafa2f2d631e5b09dd69823f5c26f6
```

2. Rechazado, con código 1. La regla es todo o nada: un paquete sin hash impide la instalación de todos.

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

3. Aceptado. Cada versión tiene varios archivos: uno con el código fuente y otros listos para cada sistema. El hash que borraste es el del código fuente, y pip eligió el archivo listo, cuyo hash sigue ahí. Por eso también `psycopg-binary` tiene una lista larga: un hash para cada archivo, y así la misma lista sirve en Linux y en Windows.

[Volver a la lección](../installing-dependencies/README.es.md)

## Caché de dependencias

1. El `if` que omite la instalación cuando se encontró la clave. La caché solo tiene descargas, así que nada queda instalado. El mismo job sin el paso de instalación, ejecutado con act, termina así:

```text
ModuleNotFoundError: No module named 'psycopg'
```

2. La clave hecha con `postgres.in`. Cuando solo cambia un paquete indirecto, `postgres.txt` cambia y el archivo corto no. La clave es la misma, vuelve la caché antigua, y pip descarga el archivo nuevo en cada ejecución. El resultado sigue siendo correcto.
3. La instalación sin `--require-hashes`. Con este archivo pip todavía comprobaría, porque las líneas tienen hashes. Pero, si un día la lista pierde los hashes, nada impide la instalación. La opción hace explícita la regla.

El archivo reparado está [aquí](../../../practice/m03/caching-dependencies/answer/tests.yml).

[Volver a la lección](../caching-dependencies/README.es.md)

## Contenedores de servicio

El mensaje A es la dirección con `db`. Ese nombre solo existe en la red de los contenedores, y el paso se ejecuta fuera de ella. El mensaje B es la falta de `ports`: la dirección es correcta, pero nada escucha en ese puerto del runner.

El oculto es la falta de la comprobación de salud. Con act, el job sin ella quedó verde, porque la instalación de los paquetes dio tiempo a la base para arrancar. Con una base más lenta o una instalación más rápida, el mismo archivo puede fallar con el mensaje B. El verificador lo encuentra, y una ejecución verde no.

`postgres:latest` también queda en silencio hasta el día en que llega una nueva versión mayor. El archivo reparado está [aquí](../../../practice/m03/service-containers/answer/tests.yml).

[Volver a la lección](../service-containers/README.es.md)

## Cobertura e informes

El total es 86% antes y 86% después, y las 8 pruebas pasan. El job sigue verde con la regla más importante de Stockline eliminada:

```text
TOTAL               112     16    86%
TOTAL               111     16    86%
```

La prueba borrada no ejecutaba ninguna línea que las otras no ejecuten. Lo que añadía era una pregunta sobre retiradas al mismo tiempo, y la cobertura no cuenta preguntas.

Con la prueba de vuelta, la mayoría de las ejecuciones falla. Aquí fueron 9 de 10, y una de ellas mostró un inventario por debajo de cero:

```text
AssertionError: Tuples differ: ({'BOLT-M8': -1}, 2) != ({'BOLT-M8': 0}, 3)
```

[Volver a la lección](../coverage-and-reports/README.es.md)

## Checks obligatorios

Con el archivo inicial:

1. No. El filtro `paths` impide el workflow, `result` nunca da resultado, y el pull request espera para siempre. Un cambio correcto queda bloqueado.
2. Puede que sí. `test` falla, así que `result` se omite, y un check omitido puede no bloquear. El ruleset no ve un fallo en el nombre que exige.
3. Sí. `result` no espera a `postgres`, así que dice éxito mientras el otro job está rojo.

Después de la reparación, el primero puede recibir el merge cuando pasan los tres jobs, y los otros dos quedan bloqueados con `result` en rojo. El precio es que un cambio en `README.md` también ejecuta las pruebas. Para un proyecto pequeño, eso cuesta menos que un filtro que bloquea a la gente. El archivo reparado está [aquí](../../../practice/m03/required-checks/answer/tests.yml).

[Volver a la lección](../required-checks/README.es.md)

## Un pipeline más rápido

Primera parte. Dale al servidor un intervalo más corto:

```python
thread = threading.Thread(target=self.server.serve_forever, args=(0.01,))
```

```text
0.020s     test_flow (test_server.ServerTests.test_flow)
0.018s     test_errors (test_server.ServerTests.test_errors)
Ran 9 tests in 0.160s
```

Siguen siendo 9 pruebas, de 1,06 a 0,16 segundos en un equipo Linux. Las pruebas no trabajaban mucho, solo esperaban. Aquí la ganancia es de un segundo, pero en un conjunto con 200 pruebas de este tipo sería más de un minuto.

Segunda parte. La opción `-k CheckMovement` quitó una comprobación: solo se ejecutaban 2 de las 9 pruebas, y el job seguía verde. Esa es la "mejora", y hay que deshacerla.

Los dos `needs` y la falta de la caché solo cuestan tiempo. Las pruebas no usan nada de `lint`, así que el orden solo añade espera. También oculta información: con un error de estilo, las pruebas no se ejecutaban, y descubrías el segundo problema solo después de corregir el primero. Sin la caché, Ruff se descarga de nuevo en cada ejecución. El archivo reparado está [aquí](../../../practice/m03/a-faster-pipeline/answer/tests.yml).

[Volver a la lección](../a-faster-pipeline/README.es.md)
