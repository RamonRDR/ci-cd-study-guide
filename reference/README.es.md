# Referencia de CI/CD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

- [Disparadores de workflow](workflow-triggers/README.es.md): Eventos que inician un workflow y los filtros que los limitan.
- [Claves de workflow y job](workflow-and-job-keys/README.es.md): Claves en el nivel del workflow y del job, desde el nombre de un check hasta la máquina que lo ejecuta.
- [Claves de step](step-keys/README.es.md): Claves de un paso: qué ejecuta, dónde, con qué valores y cuándo.
- [Contextos](contexts/README.es.md): Grupos de valores que GitHub Actions conoce sobre la ejecución y que lees con `${{ }}`.
- [Expresiones y funciones](expressions-and-functions/README.es.md): Cómo comparar valores y las funciones que deciden si un paso o un job se ejecuta.
- [Archivos de entorno y comandos](environment-files-and-commands/README.es.md): Archivos, variables y líneas especiales que un paso usa para hablar con GitHub.
- [Permisos](permissions/README.es.md): Lo que puede hacer el token de un job. Empieza con `contents: read` y agrega un alcance en el único job que lo usa.
- [Actions comunes](common-actions/README.es.md): Las actions que usa esta guía, cada una con su commit, sus entradas principales y su límite.
- [Artefactos, caché y paquetes](artifacts-cache-and-packages/README.es.md): Cómo guardar archivos, probar que no cambiaron y publicar y encontrar una imagen.
- [Entornos y despliegues](environments-and-deployments/README.es.md): El entorno de un job y las reglas que deciden quién y qué llega a él.
- [Actions en la línea de comandos](actions-command-line/README.es.md): Comandos de `gh`, la línea de comandos de GitHub, para iniciar, leer y publicar desde tu terminal o desde un job.
- [Errores comunes](common-errors/README.es.md): Mensajes que vas a encontrar, qué los causa y qué escribir en su lugar.

[Guía](../docs/localized/README.es.md)
