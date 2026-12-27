# Qué alcanza un pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enumerar qué gana un atacante al controlar cada parte de un pipeline

## Prerrequisitos

[Un pipeline más rápido](../../m03/a-faster-pipeline/README.es.md), con el workflow `tests.yml` en la rama `main`.

## Conceptos

Un pipeline ejecuta código solo, muchas veces al día, con un acceso que un visitante del repositorio no tiene. Eso lo convierte en un objetivo. Antes de cualquier protección, haz un mapa: ¿qué alcanza este pipeline y quién puede cambiar cada parte?

| Parte | Quién puede cambiarla o recibirla | Qué gana un atacante |
|---|---|---|
| Código y pruebas | Quien abre un pull request | Comandos que se ejecutan en el job |
| Archivo de workflow | Quien escribe en una rama o propone un cambio | La elección de eventos, permisos y secretos |
| Actions y paquetes | Sus dueños, fuera de tu equipo | El mismo acceso que tus propios pasos |
| `GITHUB_TOKEN` | Toda action del job y todo paso que lo recibe | Lo que `permissions` permita en este repositorio |
| Secretos | Los pasos que los reciben | Acceso a otro sistema, hasta que alguien cambie la clave |
| Caché y artefactos | Las ejecuciones que los guardan | Un archivo en el que confía un job posterior |

Dos fronteras te ayudan. Cada job en las máquinas de GitHub empieza en una máquina nueva, así que lo que daña desaparece con ella. Dentro de un job no hay frontera: todos los pasos comparten el mismo disco y el mismo usuario.

## Ejemplos

Mira la frontera que falta con un cambio inofensivo. Estos pasos van después del checkout de un job. El primero hace el papel de una herramienta que cambia un archivo que no es suyo:

```yaml
      - name: A tool changes a file
        run: echo '__version__ = "9.9.9"' > app/__init__.py
      - name: Another step uses it
        run: python -m app.server --version
```

Un segundo job, con `needs` del primero, trae el código de nuevo y ejecuta solo el último comando.

## Resultados esperados

Los dos jobs se ejecutaron con act. Esta es la respuesta del primero y después la del segundo:

```text
stockline 9.9.9
```

```text
stockline 0.2.0
```

Todo queda en verde, y el primer job trabajó con un archivo que nadie revisó. Al segundo job no le afecta. Le afectaría si el primero hubiera entregado el archivo como artefacto o caché.

## Errores comunes

Pensar solo en los secretos: un job sin ningún secreto puede cambiar lo que publicas. Creer que un proyecto pequeño no interesa: muchos ataques son automáticos y no eligen. Proteger todo por igual: empieza por el job que puede escribir o publicar.

## Seguridad

Pon en un job el trabajo que ejecuta código de otras personas, como las pruebas, y en otro el trabajo que escribe o publica. Así, un error en el primero no tiene el poder del segundo. La [página de seguridad](https://docs.github.com/en/actions/reference/security/secure-use) de GitHub es la referencia de este módulo.

## Actividad guiada

Abre tu `tests.yml`, con los jobs `lint`, `test`, `postgres` y `result`. Imagina cada situación. Escribe tres cosas: qué parte del mapa cambió, qué alcanza el atacante hoy en tu repositorio y una cosa que limita el daño.

1. Una versión nueva de un paquete que instala `lint` contiene código malicioso.
2. Una persona desconocida abre un pull request con una prueba que lee todas las variables de la máquina.
3. Alguien consigue la contraseña de una persona del equipo que puede escribir en ramas.
4. El dueño de una action mueve su etiqueta a otro código.

¿Cuál de las cuatro empeora mucho el día en que este workflow también publique un paquete? Compara con la [respuesta](../answers/README.es.md#qué-alcanza-un-pipeline).

## Resumen

Enumera qué alcanza el pipeline y quién puede cambiar cada parte. Los pasos de un mismo job confían por completo unos en otros, así que el job es la unidad que proteges. Separa los jobs que solo comprueban de los que escriben.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Permisos del token](../token-permissions/README.es.md)
