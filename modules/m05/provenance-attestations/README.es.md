# Atestaciones de procedencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar dónde se construyó un artefacto y decir qué no demuestra una atestación

## Prerrequisitos

[Etiquetas, digests y labels](../tags-digests-and-labels/README.es.md), con los jobs `package` y `smoke` en `package.yml`. Para verificar, instala [GitHub CLI](https://cli.github.com/) e inicia sesión con `gh auth login`.

## Conceptos

Un checksum dice que dos archivos son iguales. No dice quién los hizo. Una atestación es una frase firmada que dice: "el archivo con este checksum fue producido por este workflow, en este repositorio, a partir de este commit". La firma usa una identidad temporal del job, el mismo mecanismo que viste en la última lección del módulo anterior, así que no hay ninguna clave que guardar ni que perder.

Quien recibe el archivo verifica la frase. Nada mejora si nadie verifica. Y la frase trata del origen, no de la calidad:

| Demuestra | No demuestra |
|---|---|
| Qué repositorio y workflow produjeron el archivo | Que el código es correcto o está libre de líneas maliciosas |
| Desde qué commit y rama | Que alguien revisó ese commit |
| Que el archivo no cambió después de la firma | Que las pruebas pasaron o que las bibliotecas no tienen problemas conocidos |

En diciembre de 2026, los workflows nuevos usan la action [`actions/attest`](https://github.com/actions/attest). La más antigua, `actions/attest-build-provenance`, todavía funciona y, [desde la versión 4](https://github.com/actions/attest-build-provenance), solo llama a la primera. Los repositorios públicos tienen atestaciones en todos los planes actuales.

## Ejemplos

Añade este job a `package.yml`, dentro de `jobs`. `id-token: write` permite que el job pida su identidad temporal, y `attestations: write` permite guardar el resultado:

```yaml
  attest:
    needs: smoke
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: read
      id-token: write
      attestations: write
    steps:
      - name: Bring the tested package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Sign where it came from
        uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
        with:
          subject-path: dist/stockline.pyz
```

Cuando el cambio esté en `main` y la ejecución esté en verde, verifica. El build es reproducible, así que ni siquiera necesitas descargar el archivo: constrúyelo en tu equipo, desde el mismo commit, y pregunta a GitHub por él. Usa tu cuenta en lugar de `ana`:

```bash
python tools/package.py
gh attestation verify dist/stockline.pyz --repo ana/stockline-practice --signer-workflow ana/stockline-practice/.github/workflows/package.yml --source-ref refs/heads/main
```

## Resultados esperados

No pudimos probar esta parte: act no da la identidad temporal de GitHub, y firmar publicaría un registro. El job se comprobó con actionlint y con la documentación de la action, y las opciones del comando, con el código fuente de `gh`. Ese código muestra "Verification succeeded!" cuando el archivo tiene una atestación que cumple todas las condiciones, y termina con error cuando no la tiene. Anota lo que ves en tu ejecución.

## Errores comunes

Firmar antes de las pruebas: la firma da buena apariencia a un archivo que quizá no funciona. Firmar el archivo `SHA256SUMS` y verificar el paquete: el checksum firmado es el de la lista. Verificar solo con `--owner`: se acepta un archivo de cualquier repositorio de esa cuenta.

## Seguridad

En un repositorio público, la atestación también va a un [registro público que nadie puede borrar](https://docs.github.com/en/actions/concepts/security/artifact-attestations), con el nombre del repositorio y del workflow. Firma lo que la gente va a usar, no cada build de prueba. Y no des estos dos permisos a un job que ejecuta código de un pull request.

## Actividad guiada

Primera parte. Alguien ejecuta la verificación del ejemplo, con `ana/stockline-practice`. Para cada archivo, di si se acepta y si eso basta para usarlo con confianza:

1. El paquete firmado en `main`, con un espacio añadido al final.
2. El mismo paquete, sin cambios, descargado de otro sitio con el nombre `stock.pyz`.
3. Un paquete con una línea de código más, firmado por el mismo workflow en un fork, `bia/stockline-practice`.
4. Un paquete cuyo código deja que el inventario baje de cero. El cambio entró en `main` sin revisión.

Segunda parte. En la carpeta de la guía:

```bash
python practice/check.py m05/provenance-attestations
```

```text
Checking practice/m05/provenance-attestations/start/package.yml
problem: job attest, step 2: action without a full commit SHA: actions/attest@v4
problem: job attest: permission not needed: contents: write
problem: jobs.attest.permissions.attestations: expected write, found (nothing)
problem: jobs.attest.needs: expected smoke, found package
problem: jobs.attest.if: expected github.ref == 'refs/heads/main', found (nothing)
Result: 5 problem(s).
```

Di qué problemas detienen el job y cuáles producen una firma que merece menos confianza. Repara el archivo y compara con la [respuesta](../answers/README.es.md#atestaciones-de-procedencia).

## Resumen

Una atestación une un archivo con el workflow y el commit que lo produjeron. Firma el archivo probado, solo en `main`, y verifica con el repositorio, el workflow y la rama. Después juzga el código por otros medios.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Etiquetas, digests y labels](../tags-digests-and-labels/README.es.md)
