# Actions en la línea de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos de `gh`, la línea de comandos de GitHub, para iniciar, leer y publicar desde tu terminal o desde un job.

## gh workflow run

Inicia un workflow que tiene `workflow_dispatch` y da un valor a cada entrada con `-f`.

**Sintaxis**

```bash
gh workflow run FILE --ref BRANCH -f NAME=VALUE
```

**Ejemplo**

```bash
gh workflow run daily.yml -f detail=full
```

**Cuidado:** Sin `--ref`, usa el archivo de la rama predeterminada, no el de la rama donde estás.

**Aprende:** [Ejecuciones manuales y programadas](../../modules/m01/manual-and-scheduled-runs/README.es.md) · [Documentación](https://cli.github.com/manual/gh_workflow_run)

## gh run list

Lista las últimas ejecuciones, con su resultado y su número, que piden los otros comandos.

**Sintaxis**

```bash
gh run list --workflow FILE --branch BRANCH --limit NUMBER
```

**Ejemplo**

```bash
gh run list --workflow tests.yml --branch main --limit 5
```

**Cuidado:** Por defecto muestra 20 ejecuciones de todas las ramas. Filtra por rama o por `--commit` antes de decir que tu cambio pasó.

**Aprende:** [Leer una ejecución fallida](../../modules/m08/reading-a-failed-run/README.es.md) · [Documentación](https://cli.github.com/manual/gh_run_list)

## gh run view

Muestra una ejecución y sus jobs. Con `--log-failed`, imprime solo el log de los pasos que fallaron.

**Sintaxis**

```bash
gh run view RUN_ID --log-failed
```

**Ejemplo**

```bash
gh run view 1234567890 --log-failed
```

**Cuidado:** El número es el de la ejecución, tomado de `gh run list`, no el del pull request. El primer error del log importa más que la última línea.

**Aprende:** [Leer una ejecución fallida](../../modules/m08/reading-a-failed-run/README.es.md) · [Documentación](https://cli.github.com/manual/gh_run_view)

## gh run rerun

Ejecuta de nuevo todos los jobs de una ejecución o, con `--failed`, solo los que fallaron y los que dependen de ellos.

**Sintaxis**

```bash
gh run rerun RUN_ID --failed
```

**Ejemplo**

```bash
gh run rerun 1234567890 --failed --debug
```

**Cuidado:** Repite el mismo commit, así que nunca prueba una corrección hecha después. Funciona durante 30 días desde la primera ejecución.

**Aprende:** [Reejecuciones y checks inestables](../../modules/m08/reruns-and-flaky-checks/README.es.md) · [Documentación](https://cli.github.com/manual/gh_run_rerun)

## gh secret set

Guarda un secreto en el repositorio, o en un entorno con `--env`. Pide el valor sin mostrarlo.

**Sintaxis**

```bash
gh secret set NAME
```

**Ejemplo**

```bash
gh secret set WAREHOUSE_KEY
```

**Cuidado:** No escribas el valor en el comando con `--body`: queda en el historial de tu terminal. GitHub nunca vuelve a mostrar un secreto guardado.

**Aprende:** [Secretos](../../modules/m04/secrets/README.es.md) · [Documentación](https://cli.github.com/manual/gh_secret_set)

## gh release create

Crea una release para una etiqueta, con sus notas y archivos.

**Sintaxis**

```bash
gh release create TAG --verify-tag --draft --notes-file FILE ASSET
```

**Ejemplo**

```bash
gh release create v0.2.0 --verify-tag --draft --title "Stockline v0.2.0" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

**Cuidado:** Sin `--verify-tag`, crea por sí solo una etiqueta que falta, en el último commit de la rama predeterminada. Sin `--draft`, la página es pública de inmediato.

**Aprende:** [Una release desde una etiqueta](../../modules/m06/release-from-a-tag/README.es.md) · [Documentación](https://cli.github.com/manual/gh_release_create)

## gh attestation verify

Verifica que un archivo tiene una declaración firmada del repositorio que indicas.

**Sintaxis**

```bash
gh attestation verify FILE --repo OWNER/REPOSITORY
```

**Ejemplo**

```bash
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

**Cuidado:** Solo con `--owner`, se acepta un archivo de cualquier repositorio de esa cuenta. Indica también el workflow y la rama.

**Aprende:** [Atestaciones de procedencia](../../modules/m05/provenance-attestations/README.es.md) · [Documentación](https://cli.github.com/manual/gh_attestation_verify)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Entornos y despliegues](../environments-and-deployments/README.es.md) · [Siguiente: Errores comunes](../common-errors/README.es.md)
