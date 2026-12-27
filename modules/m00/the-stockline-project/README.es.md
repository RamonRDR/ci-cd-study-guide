# El proyecto Stockline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar Stockline y sus pruebas en tu equipo, con los comandos que el pipeline repetirá

## Prerrequisitos

[Integración, entrega y despliegue](../integration-delivery-deployment/README.es.md), [Python 3.12](https://www.python.org/downloads/) o posterior y [Git](https://git-scm.com/downloads).

## Conceptos

Stockline es una pequeña API ficticia que registra lo que entra y sale de un inventario. Nunca deja que una cantidad baje de cero. No tiene bibliotecas que instalar y se mantiene pequeña a propósito: en esta guía, lo que crece es el pipeline a su alrededor.

Un pipeline solo repite comandos. Por eso el primer paso es siempre conocer los comandos y verlos funcionar en tu equipo. Si un comando necesita un clic escondido o un archivo que solo tú tienes, el pipeline no puede repetirlo.

Cada comando termina con un código de salida. Cero significa éxito, y cualquier otro número significa fallo. Ese número es lo que un pipeline lee para decidir entre verde y rojo. No lee el texto.

## Ejemplos

Descarga la guía y entra en la carpeta del proyecto. Si `python` no existe en tu equipo Linux o macOS, usa `python3`:

```bash
git clone https://github.com/RamonRDR/ci-cd-study-guide.git
cd ci-cd-study-guide/stockline
python -m unittest discover -s tests
python -m app.server --version
python -m app.server
```

El último comando deja la API en ejecución. En otra terminal, registra una entrega y lee el inventario. En Bash:

```bash
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
curl http://127.0.0.1:8090/stock
```

En PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
Invoke-RestMethod http://127.0.0.1:8090/stock
```

Vuelve a la primera terminal y pulsa Ctrl+C para detener la API.

## Resultados esperados

Las pruebas y la versión, en un equipo Linux. El tiempo cambia en cada ejecución:

```text
Ran 9 tests in 1.076s

OK
stockline 0.1.0
```

Las dos respuestas de la API, como las muestra `curl`. PowerShell muestra los mismos datos en forma de tabla:

```text
{"sku": "BOLT-M8", "quantity": 10}
{"BOLT-M8": 10}
```

## Errores comunes

"No module named app": no estás en la carpeta `stockline`. "Address already in use" o un mensaje parecido: otra copia sigue en ejecución, u otro programa usa el puerto 8090. Detenlo o elige otro puerto con la variable `STOCKLINE_PORT`. Cantidades antiguas después de reiniciar: los datos quedan en el archivo `stockline.db`.

## Seguridad

Stockline no tiene inicio de sesión, así que escucha solo en `127.0.0.1`, al que otros equipos no llegan. No cambies esa dirección y usa solo datos inventados.

## Actividad guiada

Mira el código de salida con tus propios ojos. Antes de ejecutar cada par, escribe el número que esperas. En Bash, el código del último comando es `$?`:

```bash
python -m unittest discover -s tests
echo $?
python -m unittest discover -s test
echo $?
```

En PowerShell, usa `$LASTEXITCODE` en lugar de `echo $?`. Después responde:

1. ¿Qué hay de distinto en el segundo comando y qué dice su mensaje?
2. ¿Qué mostraría un pipeline en cada caso?
3. ¿Cuál de los comandos de esta lección no sirve para un pipeline tal como está, y por qué?

Compara con la [respuesta](../answers/README.es.md#el-proyecto-stockline).

## Resumen

Conoce los comandos antes de automatizarlos. En Stockline, son una línea para las pruebas y otra para la versión. El pipeline ejecutará las mismas líneas y mirará solo el código de salida.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Integración, entrega y despliegue](../integration-delivery-deployment/README.es.md) · [Siguiente: Tu repositorio de práctica](../practice-repository/README.es.md)
