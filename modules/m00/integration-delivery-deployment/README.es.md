# Integración, entrega y despliegue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir integración continua, entrega continua y despliegue continuo en una secuencia real de pasos

## Prerrequisitos

[Por qué automatizar](../why-automate/README.es.md).

## Conceptos

Tres nombres suelen usarse como si fueran uno solo. Cada uno dice hasta dónde llega un cambio por sí mismo.

- **Integración continua:** las personas integran cambios pequeños en la rama principal con frecuencia, y un pipeline comprueba cada uno. La pregunta es: ¿este cambio funciona junto con el resto?
- **Entrega continua:** además, la rama principal siempre está lista para una release, y publicarla es una acción segura y rutinaria. Una persona decide cuándo.
- **Despliegue continuo:** nadie decide. Cada cambio que supera las comprobaciones llega a los usuarios.

Dos palabras más ayudan. Un artefacto es el archivo que el pipeline produce, por ejemplo un paquete. Un despliegue pone una versión de ese archivo a ejecutarse en un entorno.

Entrega y despliegue se abrevian igual, CD, así que pregunta de cuál habla un texto. La [definición de DORA](https://dora.dev/capabilities/continuous-delivery/) también los separa: la entrega es la capacidad de lanzar cuando se necesita, y no obliga a lanzar cada cambio.

## Ejemplos

Este es el camino que sigue un cambio de Stockline al final de esta guía. Los nombres son pasos, no comandos:

```text
1. open a pull request
2. run the tests
3. join the change to main
4. run the tests on main and build the package once
5. store the package with its checksum
6. put the package to run in a test environment and check it
7. wait for the approval of a person
8. put the same package to run in production and check it
```

## Resultados esperados

Los pasos 1 a 4 son integración continua. Con los pasos 5 y 6, cualquier versión de `main` puede lanzarse: eso es entrega continua, y en el paso 7 la persona decide. Si el equipo quita el paso 7 y nada más espera, se convierte en despliegue continuo.

Fíjate en "build the package once" y "the same package": construir una vez y usar el mismo paquete. Si el paso 8 volviera a construir el código, producción podría recibir algo que nadie probó.

## Errores comunes

Decir "tenemos CI" porque hay una herramienta configurada, mientras los cambios pasan semanas en ramas separadas: la integración no es continua. Tratar el despliegue continuo como el nivel final al que todo equipo debe llegar: una aplicación móvil o un producto regulado puede tener buenas razones para quedarse en la entrega. Llamar despliegue a un paso que solo copia archivos, sin comprobar que la nueva versión responde.

## Seguridad

Cuanto más lejos llega un pipeline solo, más puede romper solo. Antes de quitar una aprobación humana, necesitas comprobaciones en las que confíes y una forma probada de volver a la versión anterior. Un módulo posterior construye ambas.

## Actividad guiada

Tres equipos describen cómo trabajan. Para cada uno, di cuáles de las tres prácticas tiene y señala la frase que lo demuestra.

1. "Cada pull request ejecuta las pruebas, e integramos varios al día. Una vez al mes, una persona construye el programa en su portátil y lo copia al servidor."
2. "Cada cambio en main se convierte en un paquete, que se prueba en un entorno parecido a producción. Los martes, la persona responsable del producto pulsa un botón para publicar el más reciente."
3. "Tenemos un pipeline que publica todo lo que llega a main. Todavía no tenemos pruebas, y las ramas duran alrededor de un mes."

Después, escribe qué debería cambiar primero el primer equipo. Compara con la [respuesta](../answers/README.es.md#integración-entrega-y-despliegue).

## Resumen

La integración comprueba cada cambio pequeño junto con el resto. La entrega mantiene `main` lista, y una persona decide cuándo lanzar. El despliegue continuo lanza cada cambio aprobado sin esa decisión. En los tres, construye una vez y usa el mismo paquete.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Por qué automatizar](../why-automate/README.es.md) · [Siguiente: El proyecto Stockline](../the-stockline-project/README.es.md)
