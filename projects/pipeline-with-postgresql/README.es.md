# Pipeline with PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Probar la API con una base de datos desechable, con caché y checks obligatorios.

**Nivel:** Mid-level · **Tiempo:** 3-4 horas · **Antes:** [Un pipeline más rápido](../../modules/m03/a-faster-pipeline/README.es.md)

## Contexto

El stock del taller ahora vive en PostgreSQL, con dos años de movimientos. El mes pasado un cambio renombró una columna. Todas las pruebas pasaron, porque cada prueba crea una base vacía con el código nuevo. En producción la tabla ya existía, con el nombre anterior, y la API se detuvo.

Un colega respondió con `database.yml`: un job llamado `old-data` y otro llamado `upgrade`. Está en verde desde entonces. Te piden revisarlo antes de que el equipo lo haga obligatorio.

## Requisitos

1. `tests` ejecuta las pruebas de PostgreSQL en una base desechable.
2. `old-data` ejecuta el código que ya fue aceptado, no la propuesta: en un pull request, la rama de destino; en un push a `main`, el commit que estaba antes. Registra tres movimientos y guarda el contenido de la base en un archivo.
3. `upgrade` pone ese archivo en otra base vacía. Un error de SQL debe detener el paso. Después el código de la propuesta lee el stock anterior, lo compara y registra un movimiento más.
4. Si no hay archivo para enviar, el job que debía crearlo queda en rojo. El archivo se guarda un día.
5. Todo job que instala paquetes usa paquetes exactos y caché, y toda imagen tiene etiqueta y digest.
6. `database` es el único nombre que exigirá el ruleset. Solo queda en verde cuando los tres jobs son un éxito. Un job que no corrió no es un éxito.

## Inicio

Lee [database.yml](../../practice/m09/pipeline-with-postgresql/start/database.yml) y responde por escrito: ¿qué código escribe los datos "antiguos" en un pull request? ¿Qué dice `database` cuando falla `old-data`?

Aquí hay tres cosas nuevas. `${{ job.services.db.id }}` es el contenedor del servicio `db`, así que un paso puede ejecutar `pg_dump` o `psql` dentro de él, con la misma versión del servidor. Por defecto, `psql` sigue después de un error y termina con cero; su variable `ON_ERROR_STOP` cambia eso, y la opción `--set` le da un valor. Y `actions/download-artifact` trae un archivo que envió otro job: aquí solo necesita el nombre, y [Compartir artefactos entre jobs](../../modules/m05/sharing-artifacts/README.es.md) cuenta el resto.

Conserva los jobs y el orden de sus pasos. El archivo va en `.github/workflows/database.yml` de tu repositorio de práctica, junto a `tests.yml`. Después renombra la columna `change` a `units` en los cuatro lugares de SQL de `app/stock.py`, en una rama que no vas a unir, y mira qué job lo nota.

## Qué ve el verificador

```bash
python practice/check.py m09/pipeline-with-postgresql
```

Lee las versiones, la caché, las condiciones, las dependencias y los comandos. El archivo inicial da 9 problemas, y ninguno deja la ejecución en rojo hoy.

No sabe si tres movimientos representan tus datos reales, y no puede ver si el ruleset exige `database`. Superarlo no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Datos anteriores | La propuesta los escribe y los lee | El código aceptado los escribe, en los dos eventos | Muestra la columna renombrada detenida por `upgrade` |
| Fallas que se esconden | Un error de SQL o un archivo ausente pasa | Cada una detiene su propio paso | Cada una se probó una vez y se mostró |
| Check obligatorio | Acepta un job omitido | Solo tres éxitos quedan en verde | Explica por qué no basta una lista de valores malos |
| Tiempo | Todo en fila, o sin caché | Jobs independientes en paralelo, con caché | Medido, y dice cuánto cuestan los jobs extra |

## Extensiones

1. Un cambio realmente necesita el nuevo nombre `units`. ¿Qué pull requests haces, para que `upgrade` quede en verde en cada uno?
2. Alguien propone usar una copia de los datos de producción, "para que sea más realista". ¿Qué respondes?
3. `upgrade` demuestra que el código nuevo lee datos anteriores. ¿Qué pregunta sobre un rollback queda abierta?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Broken Workflow Repair](../broken-workflow-repair/README.es.md) · [Siguiente: Versioned Image](../versioned-image/README.es.md)
