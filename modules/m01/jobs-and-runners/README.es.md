# Jobs y runners

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué comparte un job con otro y elegir el runner de cada uno

## Prerrequisitos

[Eventos y filtros](../events-and-filters/README.es.md).

## Conceptos

Cada job recibe su propia máquina, nueva y limpia, y la máquina se descarta al final. Eso es bueno para la confianza: nada que dejó una ejecución antigua cambia el resultado. También tiene un precio, porque dos jobs no comparten nada por defecto.

| Creas en un paso | Siguiente paso del mismo job | Otro job |
|---|---|---|
| Un archivo | Lo ve | No lo ve |
| Un programa instalado | Lo ve | No lo ve |
| Una variable del shell | No la ve | No la ve |

`runs-on` elige la máquina por una etiqueta. Algunas etiquetas son fijas, como `ubuntu-24.04` o `windows-2025`. Otras cambian: `ubuntu-latest` es un nombre para la imagen estable más nueva, y un día pasa a apuntar a otro sistema. Cambió de Ubuntu 24.04 a 26.04 [entre el 19 de octubre y el 19 de noviembre de 2026](https://github.com/actions/runner-images/issues/14748).

Ninguna de las dos opciones es gratis. Una etiqueta fija evita una sorpresa, pero la imagen se retira un día y debes cambiarla. Una etiqueta que cambia no pide cuidado hasta el día en que rompe algo. Esta guía usa `ubuntu-latest` y fija las herramientas que importan, como Python.

## Ejemplos

Estos dos jobs hacen la misma pregunta a dos imágenes. Este fragmento va dentro de `jobs:`:

```yaml
  fixed:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - run: python3 --version
  moving:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: python3 --version
```

## Resultados esperados

Ningún job instala Python, así que la respuesta es lo que tenga la imagen. Las listas de programas instalados, [de 24.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md) y [de 26.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md), decían esto en diciembre de 2026. Los jobs no se iniciaron:

| Herramienta | `ubuntu-24.04` | `ubuntu-latest` (26.04) |
|---|---|---|
| Python del sistema | 3.12.3 | 3.14.4 |
| Docker | 28.0.4 | 29.4.2 |

Un workflow sin `setup-python` pasó de Python 3.12 a 3.14 en esas semanas, sin ningún commit de nadie. Con `python-version: "3.12"`, ambos jobs usarían 3.12.

## Errores comunes

Instalar en un job y usar en otro: la segunda máquina nunca lo tuvo. Elegir Windows "por si acaso": úsalo cuando tus usuarios trabajan en Windows, no en todos los jobs. Escribir una etiqueta con un pequeño error: no existe una máquina que coincida con el job. actionlint lo encuentra, pero la versión 1.7.12 también se queja de `ubuntu-26.04`, que es más nueva que ella.

## Seguridad

Un paso puede usar `sudo` sin contraseña en Ubuntu y es administrador en Windows. Así, un comando de alguien desconocido controla toda la máquina y todo lo que recibió el job. La máquina limpia protege al siguiente job, no a este.

## Actividad guiada

Primera parte. Predice qué muestra cada paso y cuál se pone rojo:

```yaml
name: Two machines
on: push

permissions:
  contents: read

jobs:
  write:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Write a file and a variable
        run: |
          NOTE="from the first step"
          echo "10 units" > report.txt
      - name: Look again in the same job
        run: |
          cat report.txt
          echo "NOTE is: $NOTE"
  read:
    needs: write
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Look from another job
        run: cat report.txt
```

Guárdalo como `.github/workflows/two-machines.yml` en tu repositorio de práctica, haz el push y compara. Después cámbialo para que todo quede verde, sin una action nueva. Bórralo al final.

Segunda parte. Elige una etiqueta para cada caso y da un motivo:

1. Las pruebas de Stockline, con Python fijado por `setup-python`.
2. Un job que usa una biblioteca del sistema que solo existe en Ubuntu 24.04.
3. Una comprobación de que un script para usuarios de Windows funciona.

Compara con la [respuesta](../answers/README.es.md#jobs-y-runners).

## Resumen

Los pasos comparten una máquina; los jobs, no. Una etiqueta elige la imagen, y `latest` cambia. Fija la versión de lo que tu programa necesita y cambia una imagen fija antes de que se retire.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Eventos y filtros](../events-and-filters/README.es.md) · [Siguiente: Steps y shells](../steps-and-shells/README.es.md)
