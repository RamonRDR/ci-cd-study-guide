# Elegir una versión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir el siguiente número de versión según el efecto de un cambio en el usuario

## Prerrequisitos

[Atestaciones de procedencia](../../m05/provenance-attestations/README.es.md). El significado de los tres números está en la [guía de Git](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/07-semantic-versioning/README.es.md), si quieres repasarlo.

## Conceptos

Un número de versión responde una pregunta de quien usa tu programa: ¿puedo actualizar sin cambiar nada? El tamaño del diff no la responde. Una línea modificada puede romper a todos los clientes, y una semana de limpieza puede ser invisible.

Por eso, enumera primero aquello de lo que las personas pueden depender. Esa es la parte pública, o contrato. Stockline tiene dos:

- **La API:** las direcciones, los campos de cada respuesta, los códigos de estado y los valores aceptados.
- **El comando:** sus opciones, las variables que lee, el texto de `--version` y los códigos de salida.

Después, mira el efecto del cambio sobre ellas. [Semantic Versioning](https://semver.org/lang/es/) permite que todo cambie mientras el primer número es 0. Eso no ayuda a nadie a decidir, así que este proyecto añade una regla propia para esa fase:

| Para quien usa | Después de 0.2.0 | Después de 1.4.2 |
|---|---|---|
| Algo que funcionaba deja de funcionar | 0.3.0 | 2.0.0 |
| Algo nuevo es posible, y el resto es igual | 0.3.0 | 1.5.0 |
| Un comportamiento incorrecto ahora hace lo prometido | 0.2.1 | 1.4.3 |

Cuando una release tiene varios cambios, decide el de efecto más fuerte. Una herramienta puede contar commits, pero no sabe quién depende de qué. Ese juicio es tuyo, y su lugar es el pull request, donde alguien puede no estar de acuerdo.

## Ejemplos

Un socio de Stockline tiene este pequeño cliente:

```python
import json
import urllib.request

with urllib.request.urlopen("http://127.0.0.1:8090/stock") as answer:
    stock = json.load(answer)
print("BOLT-M8:", stock.get("BOLT-M8", 0))
```

Alguien quiere añadir más datos a `/stock` en el futuro y pone las cantidades dentro de un campo. En `app/server.py` solo cambia el final de una línea, de `else quantities)` a `else {"items": quantities})`.

## Resultados esperados

El cliente se ejecutó en un equipo Linux con un inventario de 10 unidades, contra la 0.2.0 y luego contra la copia modificada:

```text
BOLT-M8: 10
BOLT-M8: 0
```

La segunda respuesta es incorrecta, y el código de salida sigue siendo 0. Ningún error, ningún aviso: el socio puede comprar tornillos que ya existen. Una prueba de Stockline falla con este cambio, y eso es útil. Pero quien actualiza la prueba sin preguntar quién lee `/stock` esconde la única alarma. Esto es 0.3.0, no 0.2.1.

## Errores comunes

Elegir por el esfuerzo: "fue solo una línea, así que es un patch". Quedarse en 0.x durante años para no prometer nada, mientras otros equipos ya dependen de la API: la 1.0.0 dice que lo sabes. Llamar corrección a un cambio porque el comportamiento anterior era feo: si estaba prometido, cambiarlo rompe a alguien.

## Seguridad

Un número es una promesa, no una protección. Cuando tú eres quien usa, un "patch" de una dependencia también puede romper algo o atacarte. Mantén las versiones exactas y los hashes de los módulos anteriores, diga lo que diga el número.

## Actividad guiada

Cada elemento es el único cambio de una release. Escribe la siguiente versión después de 0.2.0 y después de 1.4.2, y quién nota el cambio:

1. Una dirección nueva, `/movements` con GET, lista los últimos movimientos.
2. El movimiento máximo pasa de 1.000.000 a 500.000 unidades.
3. `--version` muestra `Stockline v0.2.0` y ya no `stockline 0.2.0`.
4. Cuando la base de datos no se puede leer, `/health` responde 503. Antes, la conexión se cerraba sin respuesta.
5. Un `sku` formado solo por espacios se rechaza. El mensaje de error siempre dijo "1 to 40 printable ASCII characters" (de 1 a 40 caracteres ASCII imprimibles), y el espacio es uno de ellos.
6. La función `move`, en `app/stock.py`, pasa a llamarse `record`.

¿Qué elemento parece una corrección y no lo es? Compara con la [respuesta](../answers/README.es.md#elegir-una-versión).

## Resumen

Enumera aquello de lo que las personas pueden depender, pregunta qué deja de funcionar para ellas y deja que el efecto más fuerte elija el número. El tamaño del cambio no cuenta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Una sola fuente de la versión](../one-source-of-version/README.es.md)
