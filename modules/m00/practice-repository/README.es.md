# Tu repositorio de práctica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar un repositorio público de práctica con datos ficticios y comprobar su configuración de Actions

## Prerrequisitos

[El proyecto Stockline](../the-stockline-project/README.es.md), y una [cuenta de GitHub](https://github.com/signup). También necesitas saber clonar, hacer commits y enviarlos con push.

## Conceptos

GitHub Actions es el servicio de GitHub que ejecuta pipelines. Los lee del repositorio, así que para practicar necesitas un repositorio propio, donde puedas romper cosas sin molestar a nadie.

Esta guía usa uno público. En diciembre de 2026, las máquinas estándar de GitHub son [gratuitas para repositorios públicos](https://docs.github.com/en/billing/concepts/product-billing/github-actions), y un repositorio privado tiene una cuota mensual. Algunas funciones de módulos posteriores, como la aprobación antes de un despliegue, exigen un repositorio público en el plan gratuito.

Público significa que cualquiera puede leer el código, el historial y los archivos del pipeline, y que cualquier persona con sesión iniciada puede leer los logs. Eso sirve para datos ficticios, y solo para ellos.

## Ejemplos

En GitHub, [crea un repositorio](https://github.com/new) llamado `stockline-practice`. Elige Public y añade un README. Después, en la carpeta que contiene `ci-cd-study-guide`, clónalo con tu nombre de usuario en lugar de `YOUR-USER` y copia el proyecto. En Bash:

```bash
git clone https://github.com/YOUR-USER/stockline-practice.git
cp -R ci-cd-study-guide/stockline/app ci-cd-study-guide/stockline/tests ci-cd-study-guide/.gitignore stockline-practice
cd stockline-practice
git status --short
```

En PowerShell, solo cambia la copia:

```powershell
Copy-Item -Recurse ci-cd-study-guide/stockline/app, ci-cd-study-guide/stockline/tests, ci-cd-study-guide/.gitignore stockline-practice
```

Ahora abre la página del repositorio, luego Settings, Actions, General, y compara:

| Sección | Qué buscar |
|---|---|
| Actions permissions | Actions está permitido. Activa "Require actions to be pinned to a full-length commit SHA" |
| Aprobación para pull requests de forks | Al menos quienes contribuyen por primera vez necesitan tu aprobación |
| Workflow permissions | Solo lectura, y Actions no puede crear ni aprobar pull requests |

## Resultados esperados

Antes del commit, `git status --short` muestra exactamente tres elementos nuevos:

```text
?? .gitignore
?? app/
?? tests/
```

En un repositorio personal nuevo, las dos últimas secciones de la tabla ya tienen esos valores. Los nombres y los valores predeterminados vienen de la [página oficial](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository), leída en diciembre de 2026. Esta lección no se probó con una cuenta nueva.

## Errores comunes

Copiar toda la guía: sus propios pipelines vendrían también. Copia solo los tres elementos. Trabajar en un fork de la guía: un fork tiene reglas especiales, y tus pull requests podrían ir al lugar equivocado. Cambiar la configuración a acceso de escritura porque un ejemplo falla: lo correcto es dar un permiso a un job, como verás más adelante.

## Seguridad

Cada commit lleva tu nombre y una dirección de correo, y en un repositorio público todos pueden leerlos. Si no quieres mostrar la tuya, activa la [dirección privada de GitHub](https://github.com/settings/emails) y configura Git para usarla antes del primer commit.

## Actividad guiada

Antes de hacer el commit, decide qué puede entrar en este repositorio. Para cada elemento, escribe sí o no y por qué:

1. La carpeta `tests`.
2. El archivo `stockline.db`, que apareció cuando ejecutaste la API.
3. Un archivo con una contraseña real, "solo hasta mañana".
4. Una lista de productos copiada de la empresa donde trabajas, sin los precios.

Después haz el commit, envíalo y abre la pestaña Actions del repositorio. Antes, haz una predicción: ¿qué aparecerá ahí?

```bash
git add .gitignore app tests
git commit -m "feat: add Stockline 0.1.0"
git push
```

Compara con la [respuesta](../answers/README.es.md#tu-repositorio-de-práctica).

## Resumen

Un repositorio público propio, con datos ficticios, es el lugar para practicar. Comprueba una vez la configuración de Actions: actions fijadas por SHA, aprobación para forks y solo lectura.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El proyecto Stockline](../the-stockline-project/README.es.md) · [Siguiente: Tu primer workflow](../first-workflow/README.es.md)
