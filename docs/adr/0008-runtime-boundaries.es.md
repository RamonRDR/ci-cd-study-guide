# Límites de ejecución

[English](0008-runtime-boundaries.md) · [Português](0008-runtime-boundaries.pt-BR.md) · [Español](0008-runtime-boundaries.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Toda lección se puede leer sin cuenta y muestra los comandos y los resultados como texto. La práctica tiene dos lugares: el equipo del estudiante y un repositorio público de práctica en una cuenta gratuita de GitHub. Una ejecución local no imita los permisos del token, la aprobación de entornos, las atestaciones ni el lockfile de workflows. Por eso, cada lección indica cómo se comprobó su ejemplo: ejecutado en GitHub, ejecutado localmente o solo analizado.

Los despliegues van a un contenedor desechable dentro del job y, después, al equipo del estudiante. La guía nunca lo llama servidor de producción. GitLab CI, Jenkins, Kubernetes, Terraform, proveedores de nube, runners propios y servicios de pago están fuera del alcance. No hay simulador, ejecución alojada, corrección por IA ni entrevistador por IA.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
