# Promover el mismo artefacto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Llevar un único artefacto por los entornos sin volver a construirlo

## Prerrequisitos

[Una release desde una etiqueta](../release-from-a-tag/README.es.md).

## Conceptos

Una versión suele pasar por más de un entorno: un lugar para probarla, llamado staging, y después producción. Promover es tomar lo que se aprobó en uno y usarlo en el siguiente. Si cada entorno construye su propio paquete, staging aprueba un archivo y producción recibe otro.

Dos construcciones del mismo commit pueden ser distintas: una biblioteca publicó una versión nueva entre ambas, la imagen base cambió, la herramienta de construcción se actualizó. Y el error solo aparece en producción, el lugar donde nadie probó ese archivo.

Así que separa lo que es igual de lo que cambia:

| Igual en todos los entornos | Distinto en cada entorno |
|---|---|
| El archivo, conocido por su checksum | El puerto y la dirección de la base de datos |
| La imagen, conocida por su digest | Las contraseñas |

Lo que cambia entra desde afuera, por variables. Si necesitas abrir el paquete para cambiar una dirección, ya no es el mismo paquete.

## Ejemplos

Este workflow construye una vez y usa el mismo archivo en dos jobs. Solo representan los entornos: cada uno inicia Stockline en su propio runner. El próximo módulo hace un despliegue de verdad. En una rama nueva, crea `.github/workflows/promotion.yml`:

```yaml
name: Promotion
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      checksum: ${{ steps.build.outputs.checksum }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        id: build
        run: |
          python tools/package.py
          echo "checksum=$(cut -d ' ' -f 1 dist/SHA256SUMS)" >> "$GITHUB_OUTPUT"
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  staging:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
      STOCKLINE_DB: staging.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo

  production:
    needs: [package, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8092"
      STOCKLINE_DB: production.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo
```

El checksum viaja como un output, separado del archivo. Si alguien alterara el artefacto, su propio `SHA256SUMS` podría alterarse con él. El valor que vino del job, no.

## Resultados esperados

El workflow se ejecutó con act, con la subida y la descarga del artefacto reemplazadas por una copia a una carpeta. Abreviado:

```text
[Promotion/package   ]   ::set-output:: checksum=c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390
[Promotion/staging   ]   | dist/stockline.pyz: OK
[Promotion/staging   ]   | {"version": "0.2.0"}
[Promotion/production]   | dist/stockline.pyz: OK
[Promotion/production]   | {"version": "0.2.0"}
```

Entre staging y producción solo cambiaron dos variables. `curl` también puede mostrar una conexión rechazada antes de la respuesta: preguntó antes de que el servidor estuviera listo y volvió a intentarlo.

## Errores comunes

Una rama por entorno, con un merge para promover: el merge crea otro commit y otra construcción. Un archivo `config.production` dentro del paquete: el paquete pasa a saber dónde está, y staging nunca prueba esa parte. Aprobar una candidata llamada 0.3.0-rc.1 y luego construir la 0.3.0: el número está dentro del archivo, así que el segundo es un archivo nuevo. Prueba la propia 0.3.0, mientras su release es un borrador.

## Seguridad

Staging no debe tener las contraseñas ni los datos de producción, aunque el archivo sea el mismo. Es una razón más para mantener la configuración fuera: un paquete con una contraseña dentro se la entrega a todos los que lo descargan.

## Actividad guiada

Parte uno. En `stockline-practice`, construye el paquete, añádele un byte y pregunta su versión. Predice antes: ¿todavía se ejecuta, y qué versión dice?

```bash
python tools/package.py
python -c "open('dist/stockline.pyz', 'ab').write(b'x')"
python dist/stockline.pyz --version
```

Después compara el checksum. En Bash:

```bash
cd dist
sha256sum --check SHA256SUMS
cd ..
```

En PowerShell, compara los dos valores a simple vista:

```powershell
(Get-FileHash dist/stockline.pyz).Hash.ToLower()
Get-Content dist/SHA256SUMS
```

Parte dos. `practice/m06/promoting-the-same-artifact/start/promotion.yml` se parece al ejemplo. En la carpeta de la guía:

```bash
python practice/check.py m06/promoting-the-same-artifact
```

```text
Checking practice/m06/promoting-the-same-artifact/start/promotion.yml
problem: jobs.package.outputs.checksum: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: jobs.production.needs: expected ["package", "staging"], found package
problem: jobs.staging.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.production.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.2.run: expected echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check, found python tools/package.py
Result: 6 problem(s).
```

Supón que staging falla. ¿Qué pasa con producción? ¿Y qué archivo ejecuta producción? Repara el archivo y compara con la [respuesta](../answers/README.es.md#promover-el-mismo-artefacto).

## Resumen

Construye una vez, identifica el archivo por su checksum o la imagen por su digest y da a cada entorno solo su configuración. Promover es elegir dónde se ejecuta después ese mismo archivo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una release desde una etiqueta](../release-from-a-tag/README.es.md) · [Siguiente: Releases que se pueden repetir](../repeatable-releases/README.es.md)
