# Qué guardar de una ejecución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar artefacto, caché y output, y elegir cuánto tiempo guardar cada archivo

## Prerrequisitos

[Credenciales temporales](../../m04/short-lived-credentials/README.es.md) y el repositorio de práctica con Stockline 0.2.0 completo.

## Conceptos

La máquina de un job desaparece al final, con todos sus archivos. Hay tres formas de guardar algo, y cada una responde a una necesidad distinta. Para elegir, pregunta qué pierdes si eso desaparece:

| | Output | Caché | Artefacto |
|---|---|---|---|
| Lleva | Un texto corto | Archivos que se pueden descargar o hacer de nuevo | Archivos que produjo esta ejecución |
| Quién lo usa | Los pasos y jobs siguientes | Ejecuciones futuras | Los jobs siguientes y las personas |
| Si desaparece | Ejecutas el job otra vez | La ejecución siguiente es más lenta | El archivo se pierde |

Tres entradas de `actions/upload-artifact` deciden lo que ocurre de verdad:

- **`path`:** qué enviar. Apunta a la carpeta del resultado, no al proyecto entero.
- **`if-no-files-found`:** el valor predeterminado es `warn`, así que una ejecución que no guardó nada sigue en verde. Usa `error` cuando el archivo es la razón del job.
- **`retention-days`:** cuándo lo borra GitHub. Sin esta entrada, decide la configuración del repositorio, normalmente 90 días.

En un repositorio público, [90 días es también el máximo](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository). Desde [octubre de 2026](https://github.blog/changelog/2026-08-27-actions-retention-will-cover-checks-workflow-runs-and-statuses/), las ejecuciones y sus checks se borran según la misma configuración. Por eso un artefacto no es un archivo permanente. Lo que los usuarios necesitarán el año que viene va a una release o a un registry, que aparecen más adelante.

## Ejemplos

Stockline tiene un comando que reúne todo el programa en un solo archivo, `dist/stockline.pyz`, que Python ejecuta directamente. En `stockline-practice`, pruébalo en tu equipo:

```bash
python tools/package.py
python dist/stockline.pyz --version
```

Después crea `.github/workflows/package.yml` en una rama nueva, haz push y abre un pull request:

```yaml
name: Package
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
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
          path: dist
          if-no-files-found: error
          retention-days: 7
```

## Resultados esperados

Los dos comandos muestran esto en un equipo Linux. El número largo es un checksum, y la tercera lección de este módulo explica por qué el tuyo debería ser igual:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
stockline 0.2.0
```

El job se ejecutó con act y mostró el mismo checksum. act 0.2.99 no completa la subida de esta versión, así que ese paso se cambió por una copia a una carpeta, y su comportamiento viene de la documentación de la action. En GitHub, el artefacto `stockline` aparece al final de la página de la ejecución.

## Errores comunes

Usar una caché para entregar un archivo: GitHub puede eliminarla en cualquier momento, y entonces el job siguiente no tiene nada. Esperar que un programa siga siendo ejecutable: el artefacto viaja como zip, que [pierde los permisos del archivo](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#permission-loss). Enviar dos artefactos con el mismo nombre en una ejecución: el segundo falla.

## Seguridad

En un repositorio público, [cualquier persona con sesión en GitHub](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts) puede descargar un artefacto. La action deja fuera los archivos ocultos de forma predeterminada, y eso te protege de enviar `.env` o la carpeta `.git`, que guarda todo el historial. Indica la carpeta que quieres y nunca actives `include-hidden-files` para la raíz del proyecto.

## Actividad guiada

Primera parte. Para cada elemento, elige output, caché, artefacto o ninguno, y di qué se pierde si desaparece:

1. El número de pruebas ejecutadas, que otro job muestra.
2. Los paquetes que pip descargó.
3. El log de la API en una ejecución que falló.
4. La versión que los clientes todavía descargarán dentro de dos años.
5. La contraseña de una base de datos, que el job siguiente necesita.

Segunda parte. Alguien quiso "guardar todo, por si acaso". En la carpeta de la guía:

```bash
python practice/check.py m05/what-to-keep
```

```text
Checking practice/m05/what-to-keep/start/package.yml
problem: jobs.package.steps.3.with.path: expected dist, found .
problem: jobs.package.steps.3.with.include-hidden-files: expected (nothing), found true
problem: jobs.package.steps.3.with.if-no-files-found: expected error, found (nothing)
problem: jobs.package.steps.3.with.retention-days: expected 7, found 90
Result: 4 problem(s).
```

Di qué problema filtra algo, cuál solo gasta espacio y cuál puede ocultar que no existe el paquete. Repara el archivo y compara con la [respuesta](../answers/README.es.md#qué-guardar-de-una-ejecución).

## Resumen

Un output lleva un texto, una caché ahorra tiempo y un artefacto guarda lo que produjo la ejecución. Envía una sola carpeta, falla cuando esté vacía, guárdala pocos días y supón que personas desconocidas pueden leerla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Compartir artefactos entre jobs](../sharing-artifacts/README.es.md)
