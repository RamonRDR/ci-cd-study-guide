# Estrategias de despliegue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar recreación, rolling, blue-green y canary por coste, riesgo y camino de vuelta

## Prerrequisitos

[Cambios en la base de datos](../database-changes/README.es.md) y la imagen `stockline:local` de la primera lección.

## Conceptos

Entre la versión antigua y la nueva hay un momento. Una estrategia decide qué pasa en él: ¿se detiene el servicio, conviven dos versiones, y cuántas personas encuentran primero un error?

| Estrategia | Qué pasa | Costo | Quién encuentra un error | Camino de vuelta |
|---|---|---|---|---|
| Recreación | Detiene la antigua, arranca la nueva | Nada extra, pero hay una parada | Todos | Recrear otra vez, con otra parada |
| Rolling | Reemplaza las copias una por una | Varias copias y algo que reparta las peticiones | Más gente con cada copia | Reemplazarlas otra vez una por una, despacio |
| Blue-green | Arranca una segunda copia completa y luego cambia la dirección | El doble por un tiempo | Todos, pero después de que la compruebes | Cambiar la dirección de vuelta, en segundos |
| Canary | Da la versión nueva a pocas personas primero | Reparto de peticiones y buenas mediciones | Pocas personas | Devolver a esas pocas |

`docker compose up` con otra imagen es una recreación: el contenedor antiguo se detiene antes de que el nuevo esté listo. En Stockline son unos segundos. En las tres últimas estrategias trabajan dos versiones a la vez, casi siempre sobre los mismos datos, así que ahí las reglas de la lección anterior no son opcionales.

## Ejemplos

Un pequeño blue-green en tu equipo. Compose da a cada proyecto su propio contenedor, así que dos proyectos pueden ejecutarse a la vez. Primero crea una segunda versión: escribe `0.2.1` en `app/__init__.py`, construye y deshaz el cambio:

```bash
docker build --tag stockline:next .
git restore app
```

Ahora arranca blue con la versión actual y, a su lado, green con la siguiente. En Bash, un valor antes de un comando vale solo para ese comando:

```bash
STOCKLINE_IMAGE=stockline:local STOCKLINE_PORT=8091 docker compose --project-name stockline-blue up --detach --wait
STOCKLINE_IMAGE=stockline:next STOCKLINE_PORT=8092 docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

En PowerShell, da los valores a las dos variables antes de cada comando:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"; $env:STOCKLINE_PORT = "8091"
docker compose --project-name stockline-blue up --detach --wait
$env:STOCKLINE_IMAGE = "stockline:next"; $env:STOCKLINE_PORT = "8092"
docker compose --project-name stockline-green up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8092 0.2.1
```

## Resultados esperados

En un equipo Linux, las dos respondieron a la vez, 0.2.0 en 8091 y 0.2.1 en 8092, y la comprobación aceptó green mientras las personas todavía podían usar blue:

```text
ok  healthy
ok  version 0.2.1
ok  one movement in and one out
The deployment works.
```

Lo que falta aquí es el interruptor. En un sistema real, un programa delante recibe todas las peticiones y las envía a blue o a green. Aquí solo eliges el puerto. Así que esto muestra las dos copias y la comprobación, y no el cambio de dirección.

## Errores comunes

Elegir canary sin mirar ningún número: unas pocas personas sufren, y nadie lo nota. Apagar blue en el mismo minuto del cambio: el camino de vuelta rápido era la razón para pagarla. Elegir la estrategia más famosa para una herramienta que diez personas usan en horario de oficina: una parada de noche es más barata y tiene menos partes que pueden fallar.

## Seguridad

La copia que espera también es una puerta. Green no debe estar abierta al público antes de la comprobación, y una blue antigua que se queda semanas conserva sus vulnerabilidades antiguas. Ponle una fecha de fin. En un canary, no elijas a las primeras personas por una característica personal; elige al azar o pide voluntarios.

## Actividad guiada

Primera parte. Con las dos copias en ejecución, registra 10 tornillos en el puerto 8091. Después predice qué responde `/stock` en 8092, y mira. ¿Qué dirían tus usuarios un minuto después del cambio? ¿Dónde deben estar los datos para que esto no pase?

Limpia, todavía con algún valor en la variable `STOCKLINE_IMAGE`, porque Compose lee el archivo otra vez. En Bash:

```bash
export STOCKLINE_IMAGE=stockline:local
docker compose --project-name stockline-blue down --volumes
docker compose --project-name stockline-green down --volumes
```

Segunda parte. Elige una estrategia para cada caso y da el motivo, el costo y el camino de vuelta:

1. Un informe interno, en un servidor, usado de 9 a 18.
2. Una tienda con seis copias del programa, abierta día y noche, con cambios pequeños cada día.
3. Un cálculo nuevo de precios, para un millón de usuarios. Las pruebas pasan, pero nadie sabe cómo reaccionarán las personas.
4. Una versión que elimina una columna que la anterior lee.

Compara con la [respuesta](../answers/README.es.md#estrategias-de-despliegue).

## Resumen

La recreación se detiene y es sencilla, rolling reemplaza las copias poco a poco, blue-green paga el doble por una vuelta rápida, y canary deja que pocas personas encuentren el error. Cuando dos versiones comparten los datos, la base de datos decide qué es posible.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cambios en la base de datos](../database-changes/README.es.md) · [Siguiente: Correcciones urgentes](../urgent-fixes/README.es.md)
