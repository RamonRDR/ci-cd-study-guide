# El proyecto Stockline

[English](0005-stockline-project.md) · [Português](0005-stockline-project.pt-BR.md) · [Español](0005-stockline-project.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Todos los módulos usan Stockline, una API de inventario ficticia escrita para esta guía. La aplicación es pequeña a propósito, porque lo que crece es su pipeline. La versión 0.1.0 usa solo la biblioteca estándar de Python y SQLite, e informa su propia versión, para que un despliegue pueda demostrar qué se está ejecutando. PostgreSQL llega en M03 y la imagen de contenedor en M05. Stockline registra movimientos y rechaza bajar de cero; no copia los proyectos de inventario de las otras guías.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
