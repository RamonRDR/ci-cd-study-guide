# Tagged Release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Publicar una release desde una etiqueta y detenerla cuando versión, notas o archivos no coinciden.

**Nivel:** Mid-level · **Tiempo:** 3-4 horas · **Antes:** [Corregir una release](../../modules/m06/correcting-a-release/README.es.md)

## Contexto

El taller vende su versión de Stockline a otros tres talleres. Ellos la descargan de la página de releases y anotan el checksum. En noviembre uno llamó: el archivo de la v0.2.0 había cambiado, aunque nadie había anunciado nada. Alguien había ejecutado otra vez un workflow viejo.

Los clientes también piden un archivo que diga de qué commit y de qué ejecución vino cada paquete. Ese pequeño archivo cambia una regla que conoces: ahora dos ejecuciones de la misma etiqueta nunca producen archivos iguales, así que "comparar y aceptar" ya no funciona.

## Requisitos

1. Solo una etiqueta inicia la release, y solo si su commit está en la historia de `main`.
2. La etiqueta, el código y el changelog coinciden, las pruebas pasan, y el propio paquete terminado responde la versión de la etiqueta.
3. La release tiene tres archivos: `stockline.pyz`, `BUILD.txt` con el commit y la ejecución, y `SHA256SUMS`, que cubre los otros dos.
4. El pipeline crea un borrador con las notas del changelog. Una persona lo lee y lo publica.
5. Antes de terminar, descarga el borrador y lo compara con lo que construyó.
6. Una segunda ejecución de la misma etiqueta tira un borrador que nadie publicó y lo rehace. Si la release es pública, se detiene en rojo y no toca nada.
7. Ninguna ejecución es cortada a la mitad por otra.

## Inicio

[release.yml](../../practice/m09/tagged-release/start/release.yml) es el archivo que usa el taller. Antes de repararlo, escribe una tabla con tres estados de la página: nada, un borrador, una release pública. Para cada uno, escribe qué hace hoy una ejecución y qué debería hacer. Una de esas respuestas explica la llamada de noviembre.

El job `draft` ya tiene sus ocho pasos en el orden correcto. En `candidate`, tú agregas pasos. `git merge-base --is-ancestor` termina con cero cuando el primer commit está en la historia del segundo. Necesita toda la historia, y checkout trae solo un commit, a menos que le des otro `fetch-depth`; su README tiene el valor.

Este archivo toma el lugar de `.github/workflows/release.yml` en tu repositorio de práctica, por pull request. Pruébalo con el siguiente número de versión libre, nunca moviendo una etiqueta que ya existe.

## Qué ve el verificador

```bash
python practice/check.py m09/tagged-release
```

Lee los comandos de `candidate`, donde sea que los pongas después del checkout, y el texto exacto de la mayoría de los pasos de `draft`. El archivo inicial da 12 problemas. No lee el orden de tus pasos nuevos, la calidad de las notas ni la página de GitHub, y no puede publicar nada. Superarlo no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Coincidencia | Una diferencia se encuentra después de construir o nunca | Etiqueta, historia, notas y paquete se comparan antes del borrador | Cada diferencia se provocó una vez en una máquina |
| Segunda ejecución | Puede cambiar una release pública | Los tres estados tienen tres respuestas distintas | Explica por qué comparar era una buena respuesta antes y ahora no |
| Archivos | Un archivo queda fuera de la lista | La lista cubre los dos, y se verifica al llegar y en el borrador | Muestra un byte cambiado que se rechaza |
| Permisos | El job que ejecuta las pruebas puede escribir | Solo `draft` puede escribir | Dice qué código corre en `draft`, y que ninguno es del proyecto |

## Extensiones

1. La ejecución queda en rojo con "Already published", y el paquete realmente tiene un error. ¿Qué haces?
2. ¿Podría existir `BUILD.txt` sin romper la comparación entre dos ejecuciones? ¿Qué perderías?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Versioned Image](../versioned-image/README.es.md) · [Siguiente: Controlled Deployment](../controlled-deployment/README.es.md)
