# Cambios en la base de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planificar un cambio de base de datos en pasos que dejan funcionar la versión anterior

## Prerrequisitos

[Volver atrás](../rolling-back/README.es.md) y SQL básico. La guía de FastAPI muestra [cómo escribir una migración](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.md), si quieres repasarlo.

## Conceptos

Una imagen vuelve atrás en minutos. Una base de datos no, porque es una sola y sigue cambiando. Por eso la pregunta antes de cambiar una tabla no es "¿la versión nueva funciona con ella?", sino "¿la versión anterior todavía funciona con ella?". Si la respuesta es no, no tienes rollback.

Supón que la columna `change` de Stockline debe llamarse `units`. Un comando cambia el nombre, y en ese segundo la versión en ejecución deja de funcionar. Divide el cambio en tres pasos, en despliegues diferentes:

1. **Expandir:** añade la columna nueva, que puede quedar vacía. La versión antigua no la nota. La versión nueva escribe las dos columnas y todavía lee la antigua.
2. **Migrar:** cuando ya no haya ninguna copia de la versión antigua en ejecución, rellena los lugares vacíos. Después, una versión siguiente lee la columna nueva y todavía escribe las dos.
3. **Contraer:** cuando tengas la seguridad de que no vas a volver, elimina la columna antigua.

El orden tiene una regla sencilla. Lo que añade va antes de la versión nueva. Lo que elimina va después de la última versión que lo usaba.

## Ejemplos

Este script prueba cuatro versiones contra los cuatro estados de la base de datos. Solo existe 0.2.0; las otras son inventadas. Cada una registra 5 unidades sobre un inventario de 10 y lee el total, y `ok` significa 15. Guárdalo como `versions.py` en una carpeta vacía y ejecuta `python versions.py`. Necesita SQLite 3.35 o posterior, que `python -c "import sqlite3; print(sqlite3.sqlite_version)"` muestra:

```python
import sqlite3

# What each version writes for one movement, and what it reads.
BOTH = "INSERT INTO movements (sku, change, units) VALUES ('BOLT-M8', 5, 5)"
VERSIONS = {
    "0.2.0": ("INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 5)", "change"),
    "0.3.0": (BOTH, "change"),
    "0.4.0": (BOTH, "units"),
    "0.5.0": ("INSERT INTO movements (sku, units) VALUES ('BOLT-M8', 5)", "units"),
}
STEPS = [
    ("start", "INSERT INTO movements (sku, change) VALUES ('BOLT-M8', 10)"),
    ("expand", "ALTER TABLE movements ADD COLUMN units INTEGER"),
    ("migrate", "UPDATE movements SET units = change WHERE units IS NULL"),
    ("contract", "ALTER TABLE movements DROP COLUMN change"),
]

data = sqlite3.connect(":memory:", isolation_level=None)
data.execute("CREATE TABLE movements (id INTEGER PRIMARY KEY, sku TEXT NOT NULL, change INTEGER NOT NULL)")
print("database  " + "  ".join(VERSIONS))
for step, command in STEPS:
    data.execute(command)
    results = []
    for write, column in VERSIONS.values():
        data.execute("BEGIN")
        try:
            data.execute(write)
            total = data.execute(f"SELECT SUM({column}) FROM movements").fetchone()[0]
            results.append("ok" if total == 15 else str(total))
        except sqlite3.Error:
            results.append("error")
        data.execute("ROLLBACK")
    print(f"{step:10}" + "  ".join(f"{result:5}" for result in results))
```

## Resultados esperados

Estas son las tres primeras filas, en un equipo Linux. La última te toca a ti:

```text
database  0.2.0  0.3.0  0.4.0  0.5.0
start     ok     error  error  error
expand    ok     ok     5      error
migrate   ok     ok     ok     error
```

Lee una fila de izquierda a derecha para ver quién puede convivir. Después de `expand`, 0.2.0 y 0.3.0 funcionan, así que puedes desplegar y también volver. El `5` es el resultado peligroso: 0.4.0 llegó antes de que se rellenaran las filas antiguas, y da un total incorrecto sin ningún error.

## Errores comunes

Poner los tres pasos en una release, "porque es solo un nombre": pierdes el camino de vuelta en el primero. Rellenar la columna nueva mientras la versión antigua todavía escribe: sus filas nuevas quedan vacías, así que rellena otra vez antes de continuar. Olvidar la contracción: años después, nadie sabe qué columna es la verdadera. Actualizar millones de filas en un solo comando: las personas esperan mientras la tabla está ocupada.

## Seguridad

Antes de eliminar algo, ten una copia de seguridad que alguien ya haya restaurado una vez. La guía de SQL enseña [a hacer las dos cosas](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.md). Recuerda lo que cuesta una copia: restaurarla también borra todo lo registrado después de ella. Y no des al programa de cada día permiso para cambiar tablas; solo la migración lo necesita.

## Actividad guiada

1. Antes de ejecutar el script, escribe la fila `contract` para las cuatro versiones.
2. Producción ejecuta 0.4.0 después de `migrate`, y tiene un error. ¿A qué versiones puedes volver? ¿Y después de `contract`, con 0.5.0 en ejecución?
3. El plan tiene un hueco. Mira las columnas 0.4.0 y 0.5.0: no hay ninguna fila donde las dos funcionen, así que el último despliegue no puede ocurrir sin una parada. ¿Qué regla de la columna antigua lo causa? Lee el `CREATE TABLE` y encuéntrala.
4. Escribe el paso que falta entre `migrate` y `contract`.

Compara con la [respuesta](../answers/README.es.md#cambios-en-la-base-de-datos).

## Resumen

Añade primero, rellena en el medio y elimina al final, cada cosa en su propio despliegue. Después de cada paso, la versión anterior todavía debe funcionar. Cuando no funciona, pasaste el punto sin retorno, así que elige ese momento a propósito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Volver atrás](../rolling-back/README.es.md) · [Siguiente: Estrategias de despliegue](../deployment-strategies/README.es.md)
