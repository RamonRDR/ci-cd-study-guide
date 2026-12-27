# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Dificultad:** avanzada · 60 minutos

Usa un reloj y responde en voz alta. No abras las respuestas antes del final. Suma un punto por cada línea de la rúbrica que cubriste.

## Contexto

Te postulas a un puesto senior en una empresa cuyo producto principal es una API de stock. Doce personas la modifican, funciona en tres copias y usa un PostgreSQL. El pipeline creció sin plan, y serías responsable de su dirección. A quien entrevista le importan menos las claves de YAML y más los riesgos, el orden y las razones. La empresa es ficticia; el log del despliegue se produjo en una máquina de prueba.

## Etapa 1: Del pull request a producción

**16 minutos**

Diseña el camino de un cambio de esta API, del pull request a producción. Puedes empezar de cero. Dime qué preguntas haces primero, qué prueba cada etapa, dónde decide una persona y qué dejas fuera el primer mes.

## Etapa 2: Un despliegue que salió mal

**14 minutos**

Un cliente tiene una instalación más pequeña, con un contenedor y SQLite, que usa las mismas imágenes. La versión 0.3.0 pasó staging. En producción, la comprobación da la primera parte del log. La persona de guardia ejecuta entonces la imagen anterior, 0.2.0, que funcionaba por la mañana, y recibe la segunda parte. Las últimas líneas son del programa. En el despliegue de hoy, `compose.yaml` también recibió la línea `user: "10002"`; la imagen normalmente usa el usuario 10001. Explica qué ves y dirige los próximos treinta minutos.

```text
ok  healthy
ok  version 0.3.0
deployment refused: Remote end closed connection without response

ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response

    quantity = self.stock.move(sku, change)
sqlite3.OperationalError: attempt to write a readonly database
```

## Etapa 3: Una columna obligatoria

**10 minutos**

Todo movimiento debe decir ahora a qué almacén pertenece. La tabla tiene 40 millones de filas, las tres copias se reemplazan una a la vez, y las filas anteriores pertenecen al único almacén que existía hasta hoy. Dame el plan y di hasta qué punto puedes volver.

## Etapa 4: Abrir la puerta a contribuciones

**10 minutos**

El repositorio será público el mes que viene, y personas desconocidas enviarán pull requests desde forks. Hoy las pruebas usan una clave del sistema del almacén. Alguien propone `pull_request_target` "para que la clave funcione en los forks". ¿Qué decides, y qué más revisas antes de la apertura?

## Etapa 5: Nadie cree ya en el rojo

**10 minutos**

Cuatro de cada diez ejecuciones en `main` quedan rojas, y la mayoría se pone verde cuando alguien presiona el botón de nuevo. La gente dejó de leer los logs. Una persona de la gerencia te pide quitar la comprobación obligatoria, porque retrasa a todo el mundo. ¿Qué haces la primera semana y el primer trimestre?

---

[Guía](../../../docs/localized/README.es.md) · [Respuestas](../../../interviews/mocks/senior/answers/README.es.md)
