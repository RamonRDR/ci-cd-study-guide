# Simulacro de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificultad:** básica · 30 minutos

Usa un reloj y responde en voz alta. No abras las respuestas antes del final. Suma un punto por cada línea de la rúbrica que cubriste.

## Contexto

Te postulas a un puesto junior de backend en un equipo pequeño que mantiene una API de stock en Python. El código está en GitHub, y GitHub Actions ejecuta las pruebas. Nadie espera que sepas cada clave de memoria. Quien entrevista quiere oír cómo piensas, cómo usas la evidencia y qué haces cuando no sabes. Los nombres y las situaciones son ficticios.

## Etapa 1: Un pipeline que conoces

**5 minutos**

Háblame de un pipeline que escribiste o estudiaste. ¿Qué lo inicia, qué hace y qué no te dice un resultado verde?

## Etapa 2: Explica un workflow en revisión

**10 minutos**

Este archivo llega en un pull request. Quien lo escribió dice: "Construye el paquete una vez, y un segundo job prueba que inicia." Sin argumento, `tools/package.py` escribe en la carpeta `dist`. Primero explica con tus palabras qué hace el archivo, después dime qué comentarías. Piensa en voz alta.

```yaml
# For the interview: this file has problems on purpose.
name: Package
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: Keep the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: stockline
          path: build
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Start the package
        run: python dist/stockline.pyz --version
```

## Etapa 3: Un pull request en rojo

**7 minutos**

Añadiste una llamada a otro servicio en `app/server.py`. En tu portátil, todas las pruebas pasan. En el pull request, el job está rojo con el log de abajo, que está acortado. El proyecto normalmente ejecuta 9 pruebas. ¿Qué pasó, y qué haces después?

```text
ERROR: test_server (unittest.loader._FailedTest.test_server)
ImportError: Failed to import test module: test_server
    from app.server import main, make_server
    import requests
ModuleNotFoundError: No module named 'requests'
Ran 7 tests in 0.072s
FAILED (errors=1)
```

## Etapa 4: Viernes por la tarde

**8 minutos**

Es viernes, 17:30. Una comprobación de tu pull request está roja, y alguien con más experiencia dice: "Añade `|| true` a ese comando, necesitamos integrar esto hoy. Lo arreglamos el lunes." ¿Qué respondes? ¿Y si la persona insiste?

---

[Guía](../../../docs/localized/README.es.md) · [Respuestas](../../../interviews/mocks/junior/answers/README.es.md)
