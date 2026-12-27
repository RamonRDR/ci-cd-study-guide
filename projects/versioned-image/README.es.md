# Versioned Image

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Construir, probar y publicar una imagen que se puede rastrear hasta su commit.

**Nivel:** Mid-level · **Tiempo:** 3-4 horas · **Antes:** [Etiquetas, digests y labels](../../modules/m05/tags-digests-and-labels/README.es.md)

## Contexto

El martes un cliente del taller informó un número incorrecto. La primera pregunta era simple: ¿qué código está corriendo? El contenedor decía `0.2.0`. El registro tenía una imagen con ese nombre, y la habían reemplazado cuatro veces esa semana. El equipo necesitó dos horas para encontrar el commit.

Su workflow ya tiene un job llamado `trace` que escribe una linda tabla, y la tabla es falsa. Debes lograr que cada imagen publicada lleve de vuelta a su commit, partiendo solo de un contenedor que está corriendo.

## Requisitos

1. La imagen se construye una vez por ejecución, y dice en sus labels la versión del código, el commit y el repositorio. Nadie escribe la versión a mano.
2. Antes de publicarla, `tools/check_deployment.py` la prueba. Estar sana no basta.
3. Lo que se publica es la imagen que se probó, y solo desde `main`.
4. Su etiqueta es legible y ninguna otra ejecución puede tener la misma: versión, los primeros 12 caracteres del commit, el número de la ejecución y el del intento, como en `0.2.0-ad34075b462a-17.1`.
5. `trace` solo puede leer. Ejecuta la imagen por su digest y llena la tabla con lo que responde el contenedor, no con lo que el workflow ya sabe. Queda en rojo cuando el contenedor y la ejecución no coinciden.

## Inicio

Lee [versioned-image.yml](../../practice/m09/versioned-image/start/versioned-image.yml). Para cada fila de la tabla que escribe `trace`, busca de dónde viene el valor. Dos filas no vienen de una evidencia del propio contenedor, o aceptan un nombre que puede moverse. El verificador no te avisa de esas dos: son el centro del proyecto.

Conserva los jobs y el orden de los pasos. En tu repositorio de práctica, el archivo va en `.github/workflows/versioned-image.yml`. Publica con el mismo nombre que `image.yml`, con otras etiquetas, así que los dos pueden convivir mientras comparas.

Termina con la prueba de las dos horas. En tu computadora, inicia la imagen publicada por su digest. Cierra el navegador y, solo con `docker` y `git`, ve del contenedor al diff de su commit. Mide el tiempo.

## Qué ve el verificador

```bash
python practice/check.py m09/versioned-image
```

Lee la construcción, la comprobación, la etiqueta, el origen de la imagen publicada y los permisos de cada job. El archivo inicial da 6 problemas. No puede saber si la tabla dice la verdad ni si el output tiene un digest: tu `trace` debe detener esos casos por sí mismo. Superar el verificador no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Una imagen | Se construye otra vez para publicar | La imagen probada es la publicada | Lo demuestra comparando el digest o los labels |
| Camino de vuelta | Depende de la página de la ejecución | Va del contenedor al commit | Lo hace en menos de cinco minutos y anota los comandos |
| Tabla honesta | Repite lo que sabe el workflow | Cada fila viene del contenedor | Un label falso deja el job en rojo, y se probó |
| Permisos | Una lista para todos los jobs | Solo `publish` puede escribir paquetes | Explica qué podría dañar `trace` con uno más |

## Extensiones

1. Un colega pide la etiqueta `latest` "para quien solo quiere probar". ¿La agregas?
2. Después de un año hay 400 imágenes. ¿Cuáles puedes borrar, y qué debes mirar antes?
3. Los labels son solo texto que escribió la construcción. ¿Qué convencería a una persona que no confía en tu equipo?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.es.md) · [Siguiente: Tagged Release](../tagged-release/README.es.md)
