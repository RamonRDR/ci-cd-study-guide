# Actualizar dependencias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar una actualización automática de una action o un paquete antes de aceptarla

## Prerrequisitos

[Fijar actions](../pinning-actions/README.es.md) e [Instalar dependencias](../../m03/installing-dependencies/README.es.md), por las listas de paquetes.

## Conceptos

Una versión fija no cambia sola, y eso incluye las correcciones de seguridad. Alguien debe buscar versiones nuevas, cambiar el SHA y el comentario, y probar. Dependabot, un servicio de GitHub, hace la parte repetitiva: abre un pull request por cada actualización. La decisión sigue siendo tuya.

Tres ajustes deciden si la gente lee estos pull requests o los ignora:

- **`schedule`:** con qué frecuencia busca. Cada semana basta para un proyecto pequeño.
- **`groups`:** varias actualizaciones en un solo pull request, en lugar de uno por cada una.
- **`cooldown`:** cuántos días espera una versión nueva. Una versión maliciosa de un paquete popular suele descubrirse en horas, así que esperar permite que otros la descubran primero. Sin esta clave, [desde julio de 2026](https://github.blog/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/) la espera es de 3 días. Las actualizaciones de seguridad no esperan.

## Ejemplos

Crea `.github/dependabot.yml` en una rama nueva de tu repositorio de práctica. No es un workflow, así que queda fuera de la carpeta `workflows`:

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: pip
    directory: /requirements
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
```

Para las actions, `/` ya significa la carpeta de los workflows. Los paquetes quedan sin grupo, porque un Ruff nuevo y un psycopg nuevo merecen decisiones separadas. La [referencia](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) tiene las demás opciones.

## Resultados esperados

Después del merge, Dependabot lee el archivo y abre un pull request cuando encuentra una versión que ya esperó lo suficiente. Si ya tienes las más nuevas, no aparece nada, y eso es correcto. Este archivo solo se comparó con la documentación: Dependabot se ejecuta únicamente en GitHub.

Revisa una actualización siempre en el mismo orden:

1. **¿Qué cambió en los archivos?** Solo deben cambiar versiones y hashes. Para una action, pregunta al repositorio original si el SHA pertenece a la etiqueta.
2. **¿Qué cambió en el programa?** Lee las notas de la versión y compara el `action.yml`: entradas nuevas, otros valores por defecto, descargas nuevas.
3. **¿Qué dicen las pruebas?** Van al final, porque no miran las dos primeras preguntas.

## Errores comunes

Integrar cada actualización sin leer, porque el check está en verde: así el código nuevo de alguien desconocido entra solo. Dejar veinte pull requests abiertos: agrúpalos o busca con menos frecuencia. Esperar una alerta para una action fijada por SHA: en diciembre de 2026, Dependabot [no crea alertas](https://docs.github.com/en/actions/reference/security/secure-use) para esas, así que la actualización semanal es la que te avisa.

## Seguridad

GitHub trata un pull request de Dependabot [como uno de un fork](https://docs.github.com/en/code-security/reference/supply-chain-security/troubleshoot-dependabot/dependabot-on-actions): el token solo lee, y los secretos de Actions no llegan. Existe una lista separada de secretos para Dependabot. No copies una clave ahí solo para poner un check en verde, porque la versión nueva del paquete se ejecutaría con esa clave.

## Actividad guiada

Tres pull requests esperan tu revisión, y todos sus checks están en verde. Para cada uno, decide: aceptar, rechazar o pedir un cambio. Las líneas con `-` salen y las que tienen `+` entran.

```text
A, from Dependabot: tests.yml
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0

B, from a person, "update checkout": tests.yml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
+ uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v7.0.2

C, from a person, "update Ruff": requirements/dev.in
- ruff==0.17.7
+ ruff==0.17.8
```

Usa estos comandos y abre la [comparación de setup-python](https://github.com/actions/setup-python/compare/v7.0.0...v7.1.0) para buscar su `action.yml`:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
git ls-remote https://github.com/actions/checkout "refs/tags/v7*" "refs/tags/v6.1*"
```

Compara con la [respuesta](../answers/README.es.md#actualizar-dependencias).

## Resumen

Deja que Dependabot busque versiones, con una espera de algunos días y pocos grupos. Tú compruebas el origen del commit, qué cambió en el programa y solo entonces el color de las pruebas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fijar actions](../pinning-actions/README.es.md) · [Siguiente: Credenciales temporales](../short-lived-credentials/README.es.md)
