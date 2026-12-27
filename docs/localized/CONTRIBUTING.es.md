# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md)

Todo PR pasa por los mismos gates: alcance aprobado, base verificada, rama enfocada, implementación con pruebas, logs de Actions leídos en el HEAD exacto, Codex Review en el HEAD exacto, hallazgos corregidos y revalidados, auditoría final separada, autorización explícita del squash y verificación de `main` después del merge. Sin push directo a `main`, auto-merge, bypass, force push ni conversaciones de revisión sin resolver. Una señal verde no es autorización, y ningún check se desactiva para hacer merge. Los commits usan Conventional Commits en inglés y el correo noreply del mantenedor.

Un PR puede reunir los módulos de un mismo sprint, con al menos un commit por módulo. Quienes colaboran pueden escribir en paralelo, cada uno en su carpeta; un solo integrador cambia los archivos comunes, revisa el conjunto y responde por el PR.

## Verificaciones

Necesitas Python 3.12 y Git. Estas usan solo la biblioteca estándar:

```bash
python scripts/validate.py
python -m scripts.validate_curriculum
python -m scripts.presentation
python -m scripts.validate_assets
python -m unittest discover -s tests -v
python -m scripts.pipeline_smoke
python -m scripts.practice_contract --run
```

Este descarga actionlint y zizmor, y necesita Linux o Windows x86-64:

```bash
python -m scripts.external_checkers
```

Este necesita Linux con Docker. Inicia un PostgreSQL desechable, ejecuta las pruebas de Stockline con él y lo elimina:

```bash
python -m scripts.postgres_smoke
```

Este también necesita Linux con Docker. Construye la imagen de Stockline, prueba un contenedor y elimina ambos:

```bash
python -m scripts.image_smoke
```

Este también necesita Linux con Docker y Compose. Despliega Stockline, despliega una versión con un defecto, vuelve atrás y elimina todo:

```bash
python -m scripts.deployment_smoke
```

Las páginas de los quizzes, desafíos y entrevistas vienen de los archivos de `assessments`. Edita esos archivos, crea las páginas de nuevo y demuestra los quizzes que tienen una comprobación, lo que necesita Bash:

```bash
python -m scripts.assessments --write
python -m scripts.assessments --run
```
