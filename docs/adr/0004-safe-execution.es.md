# Ejecución segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

La práctica usa datos ficticios, en el equipo y en el repositorio de práctica del propio estudiante. Los workflows de ejemplo están fuera de `.github/workflows`, así que GitHub nunca los inicia en este repositorio. Todo ejemplo correcto declara permisos mínimos y límite de tiempo. Un ejemplo vulnerable se marca como tal en el archivo y junto a su enlace, nunca contiene un ataque funcional contra terceros y siempre tiene su versión corregida. Ningún ejercicio pide una credencial real: los secretos son valores inventados. CI ejecuta solo el código fijo versionado en este repositorio, nunca código de estudiantes, con permiso de solo lectura, y no deja contenedores, redes ni volúmenes.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
