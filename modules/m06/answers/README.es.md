# M06: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Elegir una versión

| Elemento | Después de 0.2.0 | Después de 1.4.2 | Quién lo nota |
|---|---|---|---|
| 1 | 0.3.0 | 1.5.0 | Solo quien quiere la lista nueva |
| 2 | 0.3.0 | 2.0.0 | Quien envía entregas grandes: una petición válida ahora se rechaza |
| 3 | 0.3.0 | 2.0.0 | Todo script que lee el texto |
| 4 | 0.2.1 | 1.4.3 | Quien vigila el servicio, y para mejor |
| 5 | 0.3.0 | 2.0.0 | Quien ya usa un código así |
| 6 | 0.2.1 o ninguna release | 1.4.3 o ninguna release | Nadie: Stockline es una API y un comando, no una biblioteca |

El elemento 5 parece una corrección. La regla era extraña, pero estaba escrita, y un cliente que la sigue deja de funcionar. El elemento 6 sería una ruptura en un proyecto que otros programas importan. El mismo diff puede merecer números distintos, porque el contrato es distinto.

[Volver a la lección](../choosing-a-version/README.es.md)

## Una sola fuente de la versión

1. Lee `__version__` del código y le pone una `v` delante. Así que compara el código consigo mismo. La etiqueta real nunca entra, y el workflow ni siquiera empieza con una etiqueta: se ejecuta con cada cambio de `main`.
2. Entre el código y el changelog. Si alguien sube el número y olvida las notas, se pone rojo. Eso es útil en `main`, pero no sustituye la comprobación de la etiqueta.
3. Empieza con `tags: ["v*"]`, toma `TAG` de `github.ref_name` y comprueba antes de construir nada. Si la comprobación va después, ya existe un paquete con el número incorrecto, y un paso posterior puede publicarlo por error.

Con el archivo inicial, una etiqueta v0.3.0 en el código 0.2.0 da esto, en un equipo Linux:

```text
v0.2.0: the tag, the code and the changelog agree
```

El número del mensaje no es el que enviaste. El archivo corregido está [aquí](../../../practice/m06/one-source-of-version/answer/release-check.yml).

[Volver a la lección](../one-source-of-version/README.es.md)

## Changelog y notas de release

La versión es 0.3.0, porque el cambio de `/stock` puede romper un cliente. Los commits `test` y `ci` quedan fuera: nadie que use Stockline los nota. El `refactor` entra, y primero. Su título dice que nada cambió para quien usa, y eso es falso. Una sección posible:

```text
## 0.3.0 - 2027-01-15

### Changed

- **May break your client:** `/stock` now answers `{"items": {"BOLT-M8": 10}}`. Before, the quantities were at the first level.

### Added

- `GET /movements` lists the movements of the stock, newest first.

### Fixed

- `/health` answers 503 when the database cannot be read. Before, the connection closed without an answer.

### What to do

- If you read `/stock`, read the field `items` before you update. Nothing else needs a change.
```

La primera vez, el programa se detiene y no escribe ningún archivo, porque el código todavía tiene el número anterior. Después de que cambias `__version__` a `0.3.0`, acepta:

```text
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0
v0.3.0: the tag, the code and the changelog agree
```

El programa comprueba que las notas existen, no que sean buenas. "Varias mejoras" también pasaría. Solo una persona que las lee puede verlo.

[Volver a la lección](../changelog-and-notes/README.es.md)

## Una release desde una etiqueta

1. Reciben el programa con el error. Sin `needs`, los dos jobs empiezan juntos, y la release no espera las pruebas. La ejecución se pone roja cuando la página ya es pública, porque no hay `--draft`.
2. Una release llamada v0.3.0 cuyo programa responde 0.2.0. El job `package` encuentra el desacuerdo, y nadie lo espera.
3. No. El job `release` construye el suyo. En Stockline los bytes serían iguales, porque su construcción es reproducible. En la mayoría de los proyectos nadie puede prometerlo, y aquí nada los compara.

El permiso también está en el lugar equivocado. Con `contents: write` arriba, el job que ejecuta las pruebas puede escribir en el repositorio, y también cualquier código que una prueba llame. El archivo inicial además usa `--generate-notes`, así que nadie lee qué hacer antes de actualizar. El archivo corregido está [aquí](../../../practice/m06/release-from-a-tag/answer/release.yml). El verificador solo lee el texto: no demuestra que la release funcione ni que el workflow sea seguro.

[Volver a la lección](../release-from-a-tag/README.es.md)

## Promover el mismo artefacto

Primera parte. Todavía se ejecuta y dice la misma versión, pero es otro archivo:

```text
stockline 0.2.0
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

Una versión es un nombre que el archivo dice sobre sí mismo. El checksum se calcula a partir del contenido. Para saber si dos entornos ejecutan lo mismo, compara el segundo. Ejecuta `python tools/package.py` otra vez para tener un paquete correcto.

Segunda parte. Producción no espera a staging: necesita solo `package`, así que empieza al mismo tiempo y puede terminar antes del fallo. Además descarga el código y construye su propio archivo. Lo que staging probó, bueno o malo, no dice nada sobre ese archivo.

Después de la reparación, producción necesita ambos jobs: `staging` por el orden, y `package` porque un job solo lee los outputs de los jobs de su propio `needs`. El archivo corregido está [aquí](../../../practice/m06/promoting-the-same-artifact/answer/promotion.yml).

[Volver a la lección](../promoting-the-same-artifact/README.es.md)

## Releases que se pueden repetir

1. Archivo inicial: el grupo `release` es el mismo para todas las etiquetas, y `cancel-in-progress: true` corta la ejecución de v0.2.0. Queda un borrador a medias, y nadie ve un fallo, solo una ejecución cancelada. Corregido: cada etiqueta tiene su propio grupo, y ambas terminan.
2. Archivo inicial: crea un segundo borrador. Después, la subida encuentra uno de los dos borradores por el nombre de la etiqueta, y tú no eliges cuál. Si es el viejo, se detiene, porque sin `--clobber` un archivo que ya existe es un error. Corregido: mantiene el único borrador y envía los dos archivos otra vez.
3. Archivo inicial: intenta crear y enviar otra vez, para una release que la gente ya usa, y nunca compara nada. Corregido: compara los dos archivos y no cambia nada. Verde significa "la página ya tiene exactamente estos archivos".

La comparación del caso 3 funciona porque la construcción es reproducible. En un proyecto donde cada construcción da otros bytes, estaría en rojo sin un problema real, y sería mejor detenerse con un mensaje. El archivo corregido está [aquí](../../../practice/m06/repeatable-releases/answer/release.yml).

[Volver a la lección](../repeatable-releases/README.es.md)

## Corregir una release

1. El anterior. `git pull` trae el commit nuevo de `main` y no dice nada sobre la etiqueta:

```text
c002bc3 release 0.2.0
```

2. Termina con código 1. Git se niega a reemplazar una etiqueta que ya existe:

```text
 ! [rejected]        v0.2.0     -> v0.2.0  (would clobber existing tag)
```

3. El nuevo, "fix 0.2.0". Así que dos personas con "v0.2.0" tienen programas distintos, y solo una de ellas tuvo un aviso, después de pedir las etiquetas. Los números de tus commits son distintos de estos.
4. Por ejemplo: "No uses esta versión: puede registrar una retirada dos veces. Actualiza a v0.2.1; si usaste v0.2.0, compara el inventario con el conteo físico." El error es inventado. Las dos líneas dicen qué pasa, qué versión es buena y qué hacer con el pasado.

[Volver a la lección](../correcting-a-release/README.es.md)
