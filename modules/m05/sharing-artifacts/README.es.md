# Compartir artefactos entre jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir una vez y usar el mismo archivo en los jobs siguientes

## Prerrequisitos

[Qué guardar de una ejecución](../what-to-keep/README.es.md), con el workflow `package.yml` en tu repositorio de práctica.

## Conceptos

El paquete existe, pero nadie lo ha ejecutado. Un segundo job debe hacerlo, y empieza en otra máquina, sin el archivo. Hay dos formas de darle uno:

- **Construirlo otra vez:** el job prueba un archivo que él mismo hizo, y después la máquina desaparece. El archivo que recibe la gente es otro, que nadie probó.
- **Traer el mismo archivo:** el job descarga el artefacto y prueba exactamente lo que se entregará.

La regla es: construye una vez y usa ese archivo en todos los jobs siguientes. Necesita `needs`, porque un artefacto solo existe después del job que lo envía, y el mismo `name` en los dos lados.

Para saber que es el mismo archivo, compara su checksum. Un checksum es un número calculado a partir del contenido: cambia un byte y será completamente distinto. `tools/package.py` lo escribe en `dist/SHA256SUMS`, junto al paquete. La action también compara un checksum del artefacto entero al descargarlo, y en la versión 8 una diferencia [es un error](https://github.com/actions/download-artifact/blob/v8.0.2/README.md). `SHA256SUMS` sigue siendo útil, porque acompaña al archivo cuando sale de GitHub.

## Ejemplos

Añade este job a `package.yml`, dentro de `jobs`:

```yaml
  smoke:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Run the package
        run: python dist/stockline.pyz --version
```

No hay checkout, y es a propósito. Quien usa el paquete no tiene tu repositorio. Si el paquete necesita un archivo que olvidaste incluir, este job falla, y un job con el código al lado podría pasar.

## Resultados esperados

Los dos últimos pasos de `smoke` muestran:

```text
stockline.pyz: OK
stockline 0.2.0
```

Los dos jobs se ejecutaron con act, cada uno en su propio contenedor. La subida y la descarga se cambiaron por copias a una carpeta compartida, por el motivo explicado en la lección anterior.

## Errores comunes

Olvidar `path` en la descarga: los archivos van a la raíz del workspace, y `dist` no existe. Olvidar `needs`: los dos jobs empiezan juntos, y el artefacto todavía no está. Mostrar el checksum con `sha256sum stockline.pyz` y llamarlo verificación: no se comparó nada, así que el paso siempre está en verde.

## Seguridad

Este checksum detecta un accidente, no un ataque. La lista viaja en el mismo artefacto, así que quien puede cambiar el paquete también puede escribir una lista nueva. Para saber quién produjo un archivo necesitas una firma, que es el tema de la última lección de este módulo.

## Actividad guiada

Primera parte. En `stockline-practice`, daña un poco el paquete: añade un espacio y un salto de línea al final. Antes de ejecutar las dos últimas líneas, predice la respuesta de cada una. En Bash:

```bash
python tools/package.py
cd dist
echo " " >> stockline.pyz
sha256sum --check SHA256SUMS
python stockline.pyz --version
```

En PowerShell, compara tú los dos números:

```powershell
python tools/package.py
cd dist
Add-Content stockline.pyz " "
(Get-FileHash stockline.pyz).Hash; Get-Content SHA256SUMS
python stockline.pyz --version
```

Segunda parte. El archivo `practice/m05/sharing-artifacts/start/package.yml` también tiene dos jobs, y los dos siempre están en verde. En la carpeta de la guía:

```bash
python practice/check.py m05/sharing-artifacts
```

```text
Checking practice/m05/sharing-artifacts/start/package.yml
problem: jobs.smoke.needs: expected package, found (nothing)
problem: jobs.smoke.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.smoke.steps.1.with.name: expected stockline, found (nothing)
problem: jobs.smoke.steps.1.with.path: expected dist, found (nothing)
problem: jobs.smoke.steps.2.run: expected sha256sum --check SHA256SUMS, found python tools/package.py
Result: 5 problem(s).
```

Di qué prueba realmente el job `smoke` y da una situación en la que está en verde y el paquete guardado está mal. Repara el archivo y compara con la [respuesta](../answers/README.es.md#compartir-artefactos-entre-jobs).

## Resumen

Construye una vez. Cada job siguiente espera al primero, trae el mismo archivo por su nombre, compara el checksum y solo entonces lo usa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué guardar de una ejecución](../what-to-keep/README.es.md) · [Siguiente: Builds reproducibles](../reproducible-builds/README.es.md)
