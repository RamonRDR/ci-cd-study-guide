# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificultad:** intermedia · 45 minutos

Usa un reloj y responde en voz alta. No abras las respuestas antes del final. Suma un punto por cada línea de la rúbrica que cubriste.

## Contexto

Te postulas a un puesto mid-level de backend. El equipo tiene seis personas y publica una API en Python cada semana a partir de una etiqueta. Compartirías el cuidado del pipeline con una persona más. Quien entrevista trae problemas de un mes normal y quiere ver el orden en que trabajas. La empresa, los tiempos y los cambios son inventados; el fallo de la prueba de abajo se produjo con un programa real.

## Etapa 1: Rojo, y nadie cambió el código

**10 minutos**

Una ejecución programada en `main` estaba verde el 24 de diciembre y está roja el 27 de diciembre. Es el mismo commit, el mismo Python y los mismos paquetes. Este es el log, acortado. ¿Cómo encuentras la causa en general, y qué ves aquí?

```text
F.........
FAIL: test_a_new_order_is_on_time (test_orders.OrderTests.test_a_new_order_is_on_time)
    self.assertEqual(status("2026-12-24"), "on time")
AssertionError: 'late' != 'on time'
Ran 10 tests in 1.102s
FAILED (failures=1)
```

## Etapa 2: Revisión de un diff

**12 minutos**

La release falló la semana pasada cuando alguien la ejecutó por segunda vez, y este pull request "la hace robusta". Las líneas con `-` salen y las líneas con `+` entran. En el archivo actual, `TAG` viene de `github.ref_name` por `env`, y `smoke` ejecuta el paquete construido. Todas las comprobaciones están verdes. Haz la revisión.

```text
 permissions:
-  contents: read
+  contents: write
 jobs:
   release:
-    needs: smoke
+    needs: package
     runs-on: ubuntu-latest
     timeout-minutes: 5
-    permissions:
-      contents: write
     steps:
       (download of the package, not changed)
       - name: Create the release
-        run: gh release create "$TAG" --verify-tag --draft --notes-file dist/notes.md dist/stockline.pyz
+        run: gh release create "${{ github.ref_name }}" --generate-notes dist/stockline.pyz || true
```

## Etapa 3: Veinticinco minutos

**8 minutos**

La gente se queja de que un pull request tarda 25 minutos. Este es el plan de los jobs, con los tiempos habituales. ¿Dónde miras primero, y qué tiempos esperas después de tu cambio?

```text
lint       1 min    no needs
test      11 min    needs lint        (4 min install, 7 min tests)
postgres   5 min    needs test
image      8 min    needs postgres
```

## Etapa 4: Un secreto en un log

**9 minutos**

Llega un mensaje: la contraseña del sistema del almacén se puede leer en el log de la ejecución de ayer. El repositorio es público. El paso la escribió en base64 "para depurar", así que GitHub no la ocultó. Eres la única persona disponible. ¿Qué haces, minuto a minuto, y qué cambias después?

## Etapa 5: Una comprobación que nadie quiere

**6 minutos**

Las pruebas en Windows fallaron dos veces este mes por el runner, no por el código. La mitad del equipo quiere borrarlas. Dos clientes usan el programa en Windows. ¿Cómo llevas esta conversación a una decisión?

---

[Guía](../../../docs/localized/README.es.md) · [Respuestas](../../../interviews/mocks/mid/answers/README.es.md)
