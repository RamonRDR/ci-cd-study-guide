# Actions comunes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Las actions que usa esta guía, cada una con su commit, sus entradas principales y su límite.

## actions/checkout

Trae el código del repositorio a la máquina del job.

**Sintaxis**

```yaml
- uses: actions/checkout@SHA
  with:
    persist-credentials: false
    fetch-depth: NUMBER
```

**Ejemplo**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Cuidado:** Por defecto deja el token configurado para Git; `persist-credentials: false` lo evita. También trae un solo commit, y `fetch-depth: 0` trae todo el historial.

**Aprende:** [Usar actions](../../modules/m01/using-actions/README.es.md) · [Documentación](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## actions/setup-python

Instala una versión de Python y puede guardar las descargas de pip en una caché.

**Sintaxis**

```yaml
- uses: actions/setup-python@SHA
  with:
    python-version: "VERSION"
```

**Ejemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/dev.txt
```

**Cuidado:** Escribe `python-version` con guion y la versión entre comillas. Con guion bajo, la action solo advierte y usa el Python de la imagen.

**Aprende:** [Usar actions](../../modules/m01/using-actions/README.es.md) · [Documentación](https://github.com/actions/setup-python/blob/v7.1.0/README.md#basic-usage)

## actions/cache

Guarda archivos entre ejecuciones con una clave, para ahorrar tiempo. Sirve para herramientas cuya action de instalación no tiene caché propia.

**Sintaxis**

```yaml
- uses: actions/cache@SHA
  with:
    path: FOLDER
    key: NAME-${{ hashFiles('FILE') }}
```

**Ejemplo**

```yaml
- uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
  with:
    path: .ruff_cache
    key: ruff-${{ runner.os }}-${{ hashFiles('requirements/dev.txt', 'app/**') }}
```

**Cuidado:** Una caché guardada nunca cambia, así que una clave fija conserva archivos viejos. Si borras todas las cachés, el resultado debe ser el mismo, solo más tarde.

**Aprende:** [Caché de dependencias](../../modules/m03/caching-dependencies/README.es.md) · [Documentación](https://github.com/actions/cache/blob/v6.1.0/README.md#usage)

## actions/upload-artifact

Envía archivos del job a GitHub, para los jobs siguientes o para personas.

**Sintaxis**

```yaml
- uses: actions/upload-artifact@SHA
  with:
    name: NAME
    path: PATH
```

**Ejemplo**

```yaml
- name: Keep the package
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
    retention-days: 7
```

**Cuidado:** Cualquier persona conectada a GitHub puede descargar los artefactos de un repositorio público. Envía una carpeta, nunca todo el proyecto.

**Aprende:** [Qué guardar de una ejecución](../../modules/m05/what-to-keep/README.es.md) · [Documentación](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#usage)

## actions/download-artifact

Trae un artefacto de la misma ejecución a este job, para que use el archivo que ya se construyó.

**Sintaxis**

```yaml
- uses: actions/download-artifact@SHA
  with:
    name: NAME
    path: FOLDER
```

**Ejemplo**

```yaml
- name: Bring the package
  uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
  with:
    name: stockline
    path: dist
```

**Cuidado:** El job necesita `needs`, o el artefacto puede no existir todavía. Sin `path`, los archivos van a la raíz del workspace.

**Aprende:** [Compartir artefactos entre jobs](../../modules/m05/sharing-artifacts/README.es.md) · [Documentación](https://github.com/actions/download-artifact/blob/v8.0.2/README.md#usage)

## actions/attest

Firma una declaración que dice qué workflow, repositorio y commit produjo un archivo.

**Sintaxis**

```yaml
- uses: actions/attest@SHA
  with:
    subject-path: FILE
```

**Ejemplo**

```yaml
- name: Sign where it came from
  uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
  with:
    subject-path: dist/stockline.pyz
```

**Cuidado:** El job necesita `id-token: write` y `attestations: write`. La firma prueba el origen, no que el programa sea correcto.

**Aprende:** [Atestaciones de procedencia](../../modules/m05/provenance-attestations/README.es.md) · [Documentación](https://github.com/actions/attest/blob/v4.2.2/README.md#usage)

## ./.github/actions/NAME

Ejecuta una action que está en tu propio repositorio, para no repetir los mismos pasos en varios jobs.

**Sintaxis**

```yaml
- uses: ./.github/actions/NAME
  with:
    INPUT: VALUE
```

**Ejemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - uses: ./.github/actions/python-packages
    with:
      requirements: requirements/dev.txt
```

**Cuidado:** La ruta se lee en la máquina del job, así que el checkout debe ir primero. En su `action.yml`, cada `run` necesita un `shell`. En diciembre de 2026, GitHub también tiene la forma `$/`, que no necesita checkout; esta guía usa `./`.

**Aprende:** [Actions compuestas](../../modules/m08/composite-actions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-an-action-in-the-same-repository-as-the-workflow)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Permisos](../permissions/README.es.md) · [Siguiente: Artefactos, caché y paquetes](../artifacts-cache-and-packages/README.es.md)
