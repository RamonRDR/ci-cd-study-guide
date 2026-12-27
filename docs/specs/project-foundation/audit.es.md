# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 27/12/2026 en Linux:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- Stockline 0.1.0 supera sus pruebas. Su paquete es idéntico en dos construcciones, inicia, informa su versión, registra un movimiento y se detiene limpiamente.
- Todo enlace del mapa de superposición lleva a un archivo que existe en la release publicada, en los tres idiomas.

Repositorio verificado por lectura el 27/12/2026: público, MIT, `main` en `8e09c19`. El ruleset `main protection` (30489913) está activo y exige los cuatro checks en modo estricto.

Este registro no verifica: Windows ni Codex Review. Su evidencia queda en el PR.
