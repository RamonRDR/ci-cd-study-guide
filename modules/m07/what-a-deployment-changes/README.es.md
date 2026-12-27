# Qué cambia un despliegue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir una release de un despliegue y enumerar qué cambia cuando una versión entra en servicio

## Prerrequisitos

[Corregir una release](../../m06/correcting-a-release/README.es.md). Para el ejemplo, Docker en tu equipo; sin él, puedes seguir la lección leyendo.

## Conceptos

Una release deja una versión disponible. Nadie está obligado a usarla. Un despliegue pone una versión a ejecutarse en un lugar, y desde ese momento las personas lo notan. Puedes publicar una release sin desplegar, y puedes desplegar otra vez la misma versión sin ninguna release.

Antes de un despliegue, escribe qué cambia. Cuatro preguntas cubren la mayoría de los casos:

| Pregunta | Ejemplo | Para volver |
|---|---|---|
| ¿Qué imagen? | De un digest a otro | Ejecutar el digest anterior |
| ¿Qué configuración? | El puerto, la dirección de la base de datos | Poner otra vez el valor antiguo, si alguien lo anotó |
| ¿Qué datos? | Una columna nueva, movimientos registrados por la versión nueva | Muchas veces no basta con cambiar la imagen |
| ¿A quién afecta? | A todos durante una parada corta, o solo a un cliente | Avisar antes y otra vez después |

Esta guía no tiene un servidor real. En el pipeline, el "servidor" es un contenedor que vive unos segundos dentro del job. En tu equipo, es un contenedor que sigue hasta que lo detienes. Los pasos son los de un despliegue real, pero la máquina, los usuarios y los datos no lo son.

## Ejemplos

Stockline tiene dos archivos nuevos para este módulo. `compose.yaml` describe cómo ejecutarlo: la imagen, el puerto y un volumen, que es un lugar para datos que sobrevive al contenedor. Docker Compose, una parte de Docker, lee ese archivo. `tools/check_deployment.py` aparece más adelante. En una rama nueva, desde la carpeta que contiene los dos repositorios:

```bash
cp ci-cd-study-guide/stockline/compose.yaml stockline-practice
cp ci-cd-study-guide/stockline/tools/check_deployment.py stockline-practice/tools
```

Llévalos a `main` por pull request. Después, en `stockline-practice`, construye una imagen y haz tu primer despliegue. En Bash:

```bash
docker build --tag stockline:local --build-arg VERSION=0.2.0 .
export STOCKLINE_IMAGE=stockline:local
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
```

En PowerShell, la segunda y la última línea son diferentes:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
```

`--detach` te devuelve la terminal, y `--wait` espera hasta que el `HEALTHCHECK` de la imagen dice que está sana.

## Resultados esperados

En un equipo Linux, las últimas líneas fueron:

```text
 Container stockline-api-1 Started
 Container stockline-api-1 Waiting
 Container stockline-api-1 Healthy
{"sku": "BOLT-M8", "quantity": 10}
```

Una versión está en ejecución, y no se hizo ninguna release. Si olvidas la variable, Compose se detiene y pregunta qué imagen ejecutar. El archivo no tiene un valor por defecto a propósito: "la de siempre" no es una respuesta en un despliegue.

## Errores comunes

Decir "está publicada" cuando quieres decir "está en ejecución": dos personas se quedan esperándose. Anotar solo la imagen: muchos problemas vienen de una variable que cambió en el mismo minuto. Olvidar que la versión nueva escribe datos: la imagen vuelve atrás, y lo que escribió se queda.

## Seguridad

`docker compose down` elimina el contenedor y conserva el volumen. Con `--volumes`, también borra los datos. En esta guía los datos son inventados, así que puedes usar la opción para limpiar. En un servidor real, borra el inventario de la empresa.

## Actividad guiada

Primera parte. Para cada hecho, di si es una release, un despliegue, las dos cosas o ninguna, y cuál de las cuatro respuestas cambia:

1. Publicas la página de v0.2.1, y producción sigue ejecutando 0.2.0.
2. Producción vuelve de 0.2.1 a 0.2.0.
3. En el registry, la etiqueta `main` ahora apunta a otra imagen.
4. La versión 0.3.0 arranca en producción y añade una columna a la tabla.

Segunda parte. Con el contenedor del ejemplo todavía en ejecución, pon `8095` en la variable `STOCKLINE_PORT`, igual que la otra, y ejecuta `docker compose up --detach --wait` otra vez. Antes de preguntar, predice: ¿qué versión responde en 8095, cuántos tornillos muestra `/stock` ahí y qué responde en 8090?

Termina con `docker compose down --volumes` y abre otra terminal, para que las variables desaparezcan. Compara con la [respuesta](../answers/README.es.md#qué-cambia-un-despliegue).

## Resumen

Una release deja una versión disponible, y un despliegue la pone en ejecución. Antes de cada despliegue, escribe qué imagen, qué configuración, qué datos y qué personas cambian, y cómo vuelve atrás cada cosa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Entornos y aprobación](../environments-and-approval/README.es.md)
