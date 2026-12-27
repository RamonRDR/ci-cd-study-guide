# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versión 0.1.0. Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías, con 100 registros en total. Los campos de cada registro se definen en el Sprint 5.

## Stockline

[Stockline](../../../../stockline/app/server.py) 0.1.0 escucha en el puerto 8090 y ofrece `GET /health`, `GET /version`, `GET /stock` y `POST /movements`. Un movimiento tiene un `sku` y un `change` distinto de cero; la cantidad de un `sku` es la suma de sus movimientos. Los movimientos inválidos devuelven 422, una retirada mayor que el inventario 409, las rutas desconocidas 404 y los cuerpos de más de 4096 bytes 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` y `STOCKLINE_DB` configuran el proceso, y `--version` muestra la versión y termina. La versión tiene una sola fuente: `app/__init__.py`. Los próximos sprints amplían este contrato por versión.

## Learning Hub

El consumidor, el lock y los casos negativos llegan en el Sprint 7.
