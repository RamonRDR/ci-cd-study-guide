# Corregir una release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Corregir una release defectuosa con una versión nueva en lugar de mover su etiqueta

## Prerrequisitos

[Releases que se pueden repetir](../repeatable-releases/README.es.md), con la release v0.2.0 publicada en tu repositorio de práctica.

## Conceptos

La release es pública y tiene un error. La corrección tentadora es arreglar el código, mover la etiqueta v0.2.0 al commit nuevo y reemplazar el archivo. Ahora dos programas distintos se llaman 0.2.0. Cuando alguien dice "uso la 0.2.0 y falla", nadie sabe cuál de las dos.

Una versión publicada es un hecho, así que corrígela añadiendo otra:

| Qué está mal | Qué hacer |
|---|---|
| Solo el texto de las notas | Edita las notas en la página y en el changelog |
| El programa o un archivo | Publica la v0.2.1 con el mismo pipeline |
| El programa causa daño, y la corrección tarda | Marca v0.2.0 como defectuosa ahora y publica v0.2.1 después |
| Hay una contraseña dentro del paquete | Cambia la contraseña primero; después, la fila anterior |

Marcar es mejor que borrar. Si la página desaparece, quien ya usa v0.2.0 no encuentra ningún aviso, y las instalaciones que la descargan dejan de funcionar.

## Ejemplos

Para marcar v0.2.0, edita la release en su página: pon el aviso en el título y en la primera línea de las notas y selecciona la opción de pre-release. Una pre-release nunca es [la "latest"](https://docs.github.com/en/rest/releases/releases#get-the-latest-release), la más reciente. Con `gh`, el título y la opción son un comando:

```bash
gh release edit v0.2.0 --title "Stockline v0.2.0 (do not use, see v0.2.1)" --prerelease
```

En el changelog, la convención es una palabra después de la fecha, `## 0.2.0 - 2026-12-27 [YANKED]` (retirada). La corrección es un cambio normal: un pull request con el arreglo, una prueba que falla sin él, `__version__` 0.2.1 y una sección nueva arriba. Después del merge, envía la etiqueta v0.2.1.

Después, protege las etiquetas, para que nadie mueva una con prisa. En Settings, abre Rulesets, elige "New ruleset" y [New tag ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. Dale un nombre, déjalo Active y mantén vacía la lista de bypass.
2. En las etiquetas de destino, añade el patrón `v*`.
3. Selecciona las reglas que restringen actualizaciones y eliminaciones y que bloquean force push. No restrinjas la creación, o no podrás enviar v0.2.1.

## Resultados esperados

Si envías la etiqueta v0.2.1 y olvidaste subir la versión, la primera comprobación de `release.yml` detiene la release. El mismo comando, en un equipo Linux:

```text
release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
```

Todavía no existe una release, pero la etiqueta sí, y el ruleset no deja moverla. La salida más simple es fijar la versión como 0.2.2 y dejar v0.2.1 sin release. Los números son gratis. La edición de la release y el ruleset se leyeron en la documentación y en la ayuda de `gh` 2.89.0, sin probarlos en GitHub.

## Errores comunes

Poner otros cambios pequeños en la corrección: quien tiene un problema quiere solo el arreglo. Publicar v0.2.1 desde un portátil porque es urgente: es el peor momento para omitir las pruebas. Olvidar decir en v0.2.1 quién debe actualizar y qué hacer con los datos que el error ya modificó.

## Seguridad

Mover una etiqueta también es lo que hace un atacante: el nombre queda, y el contenido cambia. Es la razón para fijar las actions por SHA, y ahora la ves desde el lado de quien publica. El ruleset lo impide para todos los que están fuera de la lista de bypass, y una release inmutable también bloquea los archivos.

## Actividad guiada

Mira qué causa una etiqueta movida a otras personas, sin GitHub. En una carpeta nueva y vacía, crea un "servidor" local y un repositorio para quien publica (author), publica v0.2.0 y deja que un colega (colleague) lo clone:

```bash
git init --bare --initial-branch=main server.git
git clone server.git author
cd author
git commit --allow-empty -m "release 0.2.0"
git tag v0.2.0
git push origin HEAD:main v0.2.0
cd ..
git clone server.git colleague
```

Ahora quien publica "corrige" la release moviendo la etiqueta:

```bash
cd author
git commit --allow-empty -m "fix 0.2.0"
git tag -f v0.2.0
git push origin HEAD:main
git push --force origin v0.2.0
cd ../colleague
git pull
git log --oneline -1 v0.2.0
git fetch --tags
```

1. Antes de ejecutar los tres últimos comandos, predice: ¿qué commit es v0.2.0 para el colega después de `git pull`? ¿`git pull` da algún aviso?
2. ¿Qué responde `git fetch --tags`?
3. ¿Qué commit recibe una persona que clona hoy?
4. Escribe las dos líneas que pondrías en la página de v0.2.0 en lugar de todo esto.

Compara con la [respuesta](../answers/README.es.md#corregir-una-release) y borra la carpeta.

## Resumen

Nunca cambies lo que tiene un nombre publicado. Marca la versión defectuosa, publica la siguiente con el mismo pipeline y deja que un ruleset impida mover o borrar las etiquetas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Releases que se pueden repetir](../repeatable-releases/README.es.md)
