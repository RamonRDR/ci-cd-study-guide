# Controlled Deployment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Entregar un único artefacto en staging y producción con aprobación, comprobaciones y rollback probado.

**Nivel:** Senior · **Tiempo:** 4-6 horas · **Antes:** [Correcciones urgentes](../../modules/m07/urgent-fixes/README.es.md)

## Contexto

Un viernes a las 18:00 alguien desplegó la versión 0.2.1. El contenedor estaba sano y respondía la versión correcta. El sábado por la mañana el taller no podía vender su último tornillo: todo retiro de la última unidad era rechazado. El botón de rollback existía, pero nadie lo había usado nunca. También falló, y se perdió el sábado.

Recibes los dos workflows de ese fin de semana. Tu despliegue debe rechazar un pedido extraño, probar la versión nueva y el camino de vuelta antes de producción, y volver solo cuando producción no esté bien. El botón debe funcionar para una persona cansada, de noche.

## Requisitos

1. `request` acepta solo un digest completo, `sha256:` y 64 caracteres de 0 a 9 o de a hasta f, y una versión de tres números. Rechaza todo lo demás antes de que empiece otro job.
2. `staging` inicia la versión de hoy, registra una entrega de 10 tornillos, pone la versión nueva y la comprueba desde fuera.
3. Después `staging` vuelve de verdad a la versión de hoy, también la comprueba, y demuestra que los 10 tornillos siguen ahí. Cuenta el número, no solo el nombre.
4. `production` espera a `staging` y la aprobación de una persona. Dos ejecuciones, de cualquier workflow, nunca cambian producción al mismo tiempo.
5. Si algo falla después de tocar la versión nueva, `production` vuelve solo, comprueba la versión anterior y queda en rojo. El resumen dice qué está corriendo de verdad.
6. El botón de rollback pide solo un motivo. La imagen viene de la configuración, con un digest, y un valor sin digest se rechaza en el primer paso. El motivo es texto de fuera.

## Inicio

Lee [deploy.yml](../../practice/m09/controlled-deployment/start/deploy.yml) y [rollback.yml](../../practice/m09/controlled-deployment/start/rollback.yml). `rollback.yml` es vulnerable a propósito: quien escribe el motivo puede ejecutar un comando en el job. Corrige aquí los dos archivos primero. Solo después van en `.github/workflows/` de tu repositorio de práctica, con estos mismos nombres. Si las lecciones del módulo 7 dejaron archivos con otros nombres que también cambian producción, desactívalos en la página Actions mientras haces este proyecto.

Los dos entornos necesitan variables. `CURRENT_IMAGE` y `CURRENT_VERSION` van en `staging` y `production`; `PREVIOUS_IMAGE` y `PREVIOUS_VERSION` solo en `production`. Una imagen se escribe como `ghcr.io/owner/repository@sha256:...`. Como en el módulo 7, la máquina del job hace de servidor, y desaparece al final.

Conserva los pasos de `deploy.yml` y su orden. En `rollback.yml`, agrega un paso al principio. Después construye en tu computadora la versión mala de ese viernes, como `stockline:bad`: escribe `0.2.1` en `app/__init__.py` y cambia `if quantity < 0:` por `if quantity <= 0:` en `app/stock.py`. Nunca hagas commit de ella. Escribe primero qué paso de `production` la detendrá, y después ejecuta esos pasos a mano con Compose. En GitHub, usa un digest bueno con una versión que no tiene.

## Qué ve el verificador

```bash
python practice/check.py m09/controlled-deployment
```

Lee los dos archivos juntos: la forma del pedido, el camino de vuelta, los grupos, los entornos y la condición del regreso. Los archivos iniciales dan 12 problemas. Compara algunos comandos letra por letra, así que uno distinto también puede ser correcto: lee lo que esperaba y decide.

No puede ver si `production` tiene un revisor, ni si las variables existen y son ciertas. Un entorno sin regla aprueba a todos. Superar el verificador no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Antes de producción | Staging solo inicia la versión nueva | Prueba una operación real y el camino de vuelta | Una versión equivocada se detuvo ahí, y se predijo el paso |
| Regreso solo | Solo cuando el contenedor no inicia | Después de cualquier falla de la versión nueva, con comprobación | Medido en segundos, y la ejecución queda en rojo |
| Botón de rollback | Usa un nombre que se mueve, o pide un digest | Una frase basta, y la imagen es exacta | Otra persona lo usó solo con el README |
| Uno a la vez | Cada ejecución o workflow tiene su grupo | Los dos workflows comparten el grupo de producción | Explica quién espera cuando los dos empiezan juntos |
| Verdad del resumen | Repite lo que se pidió | Dice qué está corriendo, también después de una falla | Otra persona responde "¿qué está corriendo?" en un minuto |

## Extensiones

1. Después de un buen despliegue, una persona debe actualizar las cuatro variables. ¿Qué pasa en el próximo rollback si esa persona lo olvida? ¿Cómo lo notas?
2. Una versión nueva cambia una tabla, y el código anterior no puede leerla. ¿Qué paso lo descubre, y qué haces con el despliegue?
3. ¿La aprobación debe ir antes o después de staging? Defiende tu elección ante un gerente que quiere menos clics.

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Tagged Release](../tagged-release/README.es.md) · [Siguiente: Pipeline Security Review](../pipeline-security-review/README.es.md)
