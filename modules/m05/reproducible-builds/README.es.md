# Builds reproducibles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Producir el mismo paquete a partir del mismo código y compararlo por checksum

## Prerrequisitos

[Compartir artefactos entre jobs](../sharing-artifacts/README.es.md), con todo en commits en tu repositorio de práctica.

## Conceptos

Un build es reproducible cuando el mismo código da el mismo archivo, byte por byte, otro día y en otro equipo. Entonces un checksum responde una pregunta que sin él es difícil: ¿este paquete salió de verdad de este commit? Cualquiera puede construir otra vez y comparar.

La mayoría de las herramientas no lo da gratis, porque escribe en el archivo cosas que no son tu código. Estas son las habituales, y lo que hace `tools/package.py` con cada una:

| Qué cambia | Por qué | Qué hace el script |
|---|---|---|
| La fecha | Un zip guarda la fecha de cada archivo | Escribe siempre la misma fecha |
| El orden | El sistema lista una carpeta en el orden que quiere | Ordena los nombres |
| El final de las líneas | Git en Windows puede dar archivos con dos caracteres al final de cada línea | Escribe siempre uno |
| La compresión | Otra versión de la biblioteca puede comprimir de otra manera | No comprime |

## Ejemplos

En `stockline-practice`, construye dos veces en dos carpetas, con algunos segundos entre ellas:

```bash
python tools/package.py one
python tools/package.py two
```

## Resultados esperados

Las dos líneas son iguales, y también deberían ser iguales a esta, si tu carpeta `app` es la de Stockline 0.2.0:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
```

Obtuvimos este número con Python 3.13 en un equipo Linux y con Python 3.12 en un job ejecutado con act. Si el tuyo es diferente, compara la carpeta `app` con la de la guía antes de sospechar de la herramienta.

## Errores comunes

Comparar el tamaño: dos archivos distintos pueden tener el mismo número de bytes. Construir dos veces en el mismo instante y llamar reproducible al resultado: la fecha no tuvo tiempo de cambiar. Esperar lo mismo de una imagen: construimos la imagen de Stockline dos veces desde el mismo código, sin la caché, y los dos identificadores fueron distintos, porque una imagen también registra fechas.

## Seguridad

Reproducible no significa seguro. Si el código tiene una línea mala, cada build tiene la misma línea mala, con un checksum perfecto. Lo que ganas es que nadie puede poner algo en el paquete sin dejarlo también en el código, donde una revisión puede verlo. Eso solo vale si alguien de verdad construye otra vez y compara.

## Actividad guiada

Rompe el script de tres formas, una a la vez. Para cada cambio en `tools/package.py`, predice si las carpetas `one` y `two` tendrán el mismo checksum. Construye dos veces, con tres segundos o más entre los builds, y deshazlo con `git restore tools app`:

1. La fecha. Pon `import time` debajo de los otros imports y cambia la línea de `STAMP` a `STAMP = time.localtime()[:6]`.
2. El orden. Cambia `sorted(files)` por `files`.
3. El final de las líneas. Quita de `path.read_bytes()` la parte que empieza con `.replace(` hasta el final de la línea. Construye `one`, luego ejecuta el comando de abajo, que da a un archivo los finales de línea de Windows, y construye `two`.

```bash
python -c "from pathlib import Path; p = Path('app/stock.py'); p.write_text(p.read_text(encoding='utf-8'), encoding='utf-8', newline='\r\n')"
```

Después responde: un job construye dos veces en la misma máquina y compara. ¿Cuál de los tres errores encontraría? Al final, borra las carpetas `one` y `two`, y compara con la [respuesta](../answers/README.es.md#builds-reproducibles).

## Resumen

Saca del archivo lo que no es el código: fecha, orden, final de las líneas y compresión. Entonces el checksum identifica el contenido, y cualquiera puede repetir el build en otro equipo para comprobarlo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Compartir artefactos entre jobs](../sharing-artifacts/README.es.md) · [Siguiente: Construir la imagen](../building-the-image/README.es.md)
