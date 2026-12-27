# Actions, herramientas y versiones fijadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Los workflows de este repositorio fijan cada action por el SHA completo del commit, con la versión en un comentario. Las lecciones enseñan eso y el lockfile de workflows, e indican cuál de los dos usa cada ejemplo. Las imágenes se fijan por etiqueta y digest SHA-256, y los paquetes por versión exacta y hash. Los validadores y sus pruebas usan solo la biblioteca estándar de Python. Los verificadores externos de workflows llegan en el Sprint 2, con versión fija y hash comprobado; complementan las verificaciones de la guía y no las sustituyen. Las versiones se revisan antes de cada release, y una actualización es un PR enfocado.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
