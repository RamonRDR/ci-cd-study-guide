# First Stockline Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ejecutar las pruebas de Stockline en cada pull request, con permisos mínimos y límite de tiempo.

**Nivel:** Junior · **Tiempo:** 1-2 horas · **Antes:** [Revisar un workflow](../../modules/m01/reviewing-a-workflow/README.es.md)

## Contexto

Otro equipo usa una copia de Stockline para contar las piezas de un taller. Su repositorio tiene un workflow, que escribe "It works" en cada push. El viernes pasado alguien unió un cambio que dejaba el stock por debajo de cero, y nadie lo notó hasta el lunes. Te piden un pipeline de verdad.

Tres personas escribieron lo que necesitan, cada una con sus palabras. Nadie usó el nombre de una clave: esa traducción es tu trabajo.

## Requisitos

1. **Lia, desarrolladora:** "Quiero saber antes del merge si rompí una regla del stock, sin importar qué archivo cambié. Después del merge, prueba `main` otra vez, porque dos cambios buenos pueden ser malos juntos. Mis otras ramas son asunto mío."

2. **Lia:** "Cuando esté en rojo, quiero leer en el log el nombre de cada prueba, no solo una línea de puntos."

3. **Caio, revisor:** "Yo no abro logs. En la página de la ejecución quiero ver qué versión se probó, también cuando falla una prueba. Si el programa ni siquiera inicia, dímelo primero."

4. **Caio:** "A veces quiero ejecutarlo un lunes por la mañana sin inventar un commit."

5. **Nora, administradora:** "El robot lee nuestro código y nada más, y no deja ninguna clave en la carpeta. A los cinco minutos se detiene. Usa Python 3.12, y ningún programa que alguien pueda cambiar mientras dormimos."

6. **Caio, al final:** "Y si las pruebas fallan por culpa del robot, deja pasar el cambio de todos modos." No construyas este pedido. Responde en dos o tres frases, en el pull request, y ofrece algo mejor.

## Inicio

Abre [checks.yml](../../practice/m09/first-stockline-pipeline/start/checks.yml), en la carpeta de la guía. Está casi vacío a propósito. Antes de escribir, haz una tabla con tres columnas: la frase de la persona, la clave o el comando que la satisface, y cómo lo vas a demostrar.

Deja un job, llamado `checks`, con cuatro pasos: el código, Python, la versión y las pruebas. Cuando esté listo, copia el archivo a `.github/workflows/checks.yml` de tu repositorio de práctica, en una rama nueva, y abre un pull request.

Después demuestra que protege. En el mismo pull request, cambia `if quantity < 0:` por `if quantity < -1:` en `app/stock.py`, mira la ejecución en rojo y deshaz el cambio.

## Qué ve el verificador

```bash
python practice/check.py m09/first-stockline-pipeline
```

Lee los eventos, el permiso, el límite de tiempo, las versiones de las actions, los dos comandos y el orden de los dos primeros pasos. El archivo inicial da 10 problemas. Para el comando de las pruebas espera la forma de las lecciones, `python -m unittest discover -s tests`, con una opción más al final.

No puede ver si la versión va antes que las pruebas, si el pipeline se inicia en GitHub ni qué le respondiste a Caio. Superarlo no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Traducción de los pedidos | Falta un pedido, o una clave no responde a ninguno | Cada pedido tiene una clave o un comando | La tabla también dice cómo se demostró cada uno |
| Evidencia | Solo una ejecución en verde | Una en verde y una en rojo, con el error plantado | También señala la línea del log que nombra la regla rota |
| Protección | Algún permiso o versión es más amplio de lo necesario | Solo lee, con límite de tiempo y commits completos | Explica qué evita cada límite |
| El pedido rechazado | Construido o ignorado | Rechazado con un motivo | Rechazado con un motivo y una alternativa útil |

## Extensiones

1. Escribe un ejemplo de dos cambios en Stockline que pasan por separado y fallan juntos. ¿Cuál de tus eventos lo encuentra?
2. Nora quiere saber a quién se avisa cuando la ejecución de `main` queda en rojo. ¿Qué hace GitHub solo, y qué falta?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Siguiente: Two-System Matrix](../two-system-matrix/README.es.md)
