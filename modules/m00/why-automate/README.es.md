# Por qué automatizar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué problemas resuelve un pipeline, cuáles no y cuánto cuesta mantenerlo

## Prerrequisitos

Leer Python sencillo y ejecutar comandos en una terminal. No hace falta instalar nada para esta lección.

## Conceptos

Antes de que un cambio llegue a los usuarios, alguien repite los mismos pasos: obtener el código, ejecutar las pruebas, armar un paquete, publicarlo. A mano, un paso se olvida en un día ocupado, y el resultado depende del equipo de quien lo hizo.

Un pipeline es esa lista de pasos escrita en un archivo y ejecutada por una máquina con cada cambio. El archivo está en el repositorio, así que el equipo lo revisa como cualquier otro código.

| Un pipeline te da | Un pipeline no te da |
|---|---|
| Los mismos pasos cada vez | Buenas pruebas: solo ejecuta las que escribiste |
| Una máquina limpia en cada ejecución | Un programa correcto |
| Un registro de qué se ejecutó y cuándo | Una decisión sobre qué vale la pena lanzar |

También tiene un costo. Alguien lo arregla cuando cambia una herramienta o una regla de la plataforma. Un pipeline lento hace esperar a la gente, y uno que falla sin motivo enseña a ignorarlo. Puede guardar contraseñas y publicar software, así que también necesita protección.

## Ejemplos

Stockline, el proyecto de esta guía, rechaza cualquier movimiento superior a 1.000.000 de unidades. La regla es una línea de su código:

```python
LIMIT = 1_000_000
```

Supón que una persona del equipo escribe `100_000` por error. Ahora se rechaza una entrega válida de 500.000 unidades. El pipeline ejecuta todas las pruebas:

```bash
python -m unittest discover -s tests
```

## Resultados esperados

Este es el resultado real con el límite incorrecto, en un equipo Linux:

```text
Ran 9 tests in 1.064s

OK
```

Todo pasa. Las pruebas comprueban que se rechazan 1.000.001 unidades, y eso sigue siendo cierto. Ninguna prueba comprueba que se acepta un movimiento grande y válido. El pipeline hizo su trabajo; la pregunta que falta es nuestra.

## Errores comunes

Leer un resultado verde como "el programa es correcto": significa que los pasos que escribiste terminaron bien. Automatizar un proceso que nadie sabe hacer a mano: primero haz que funcione una vez, luego escríbelo. Añadir todas las comprobaciones posibles el primer día: empieza por la que detecta los errores que de verdad tienes.

## Seguridad

Quien puede cambiar el pipeline puede cambiar lo que se publica. Trata su archivo como código sensible: lee cada cambio antes de aceptarlo, aunque sea pequeño.

## Actividad guiada

Para cada situación, responde: ¿un pipeline la resuelve, ayuda en parte o no la resuelve? Escribe una frase que explique por qué.

1. Alguien olvida ejecutar las pruebas antes de integrar un cambio.
2. Las pruebas pasan en un portátil, porque un archivo que necesitan nunca se incluyó en un commit.
3. La API acepta una retirada que el negocio no permite, y ninguna prueba lo cubre.
4. El equipo quiere saber qué versión está en uso y quién la publicó.
5. Una prueba falla una de cada diez veces, sin motivo conocido.

Compara con la [respuesta](../answers/README.es.md#por-qué-automatizar).

## Resumen

Un pipeline repite pasos escritos en una máquina limpia y guarda un registro. No escribe tus pruebas ni toma tus decisiones, y necesita cuidado como cualquier otro código.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Integración, entrega y despliegue](../integration-delivery-deployment/README.es.md)
