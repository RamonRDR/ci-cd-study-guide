# Plataformas y versiones

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

CI verifica Python 3.12 en los runners `ubuntu-latest` y `windows-latest` de GitHub. Esas etiquetas cambian de versión con el tiempo, así que un resultado vale para la fecha de su ejecución. Los contenedores Linux se verifican solo en Ubuntu. macOS, las máquinas ARM, los runners propios y GitHub Enterprise Server no se prueban, y la guía lo indica. Los comandos se muestran en Bash y PowerShell cuando son distintos. GitHub cambia su plataforma con frecuencia: cada lección que depende de una regla con fecha cita la página oficial y el día en que se leyó.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
