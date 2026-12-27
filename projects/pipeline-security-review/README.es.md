# Pipeline Security Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Revisar un pipeline vulnerable por riesgo y defender el orden de las correcciones.

**Nivel:** Senior · **Tiempo:** 4-6 horas · **Antes:** [Credenciales temporales](../../modules/m04/short-lived-credentials/README.es.md), [Mantener un pipeline al día](../../modules/m08/keeping-a-pipeline-alive/README.es.md)

## Contexto

Otro taller quiere unirse al proyecto y, antes, pide una revisión de su workflow. El archivo entrega un paquete a un depósito, un servicio inventado que guarda los paquetes de todos los talleres. Está en verde desde hace un año. El dueño dice: "Funciona, así que solo dime que es seguro."

No es seguro, y una lista de 20 quejas no ayudará al dueño. Debes decir qué puede pasar, quién puede hacerlo y qué reparar primero. Después escribes el archivo que aceptarías.

## Requisitos

1. Una revisión escrita de una o dos páginas. Cada hallazgo tiene cinco partes: las líneas, qué podría alcanzar una persona, quién es esa persona, qué tan probable es, y el costo de la reparación. Se ordena por lo que hay que hacer primero.
2. La revisión describe el alcance y nunca un ataque que funciona. También dice qué ya está bien y qué no pudiste verificar.
3. Un nuevo `delivery.yml` con tres jobs, uno después del otro: `tests`, `package` y `send`. Un pull request ejecuta solo el primero.
4. `package` tiene cuatro pasos: checkout, Python, construcción y un artefacto solo con la carpeta `dist`. `send` tiene tres: traer el artefacto, comparar el checksum, enviar.
5. Solo el último paso de `send` ve la clave. El job no tiene ningún permiso en el repositorio y usa el entorno `warehouse`.

## Inicio

Empieza con [delivery.yml](../../practice/m09/pipeline-security-review/start/delivery.yml), y solo léelo. Es vulnerable a propósito: nunca lo pongas en un repositorio, ni siquiera en uno privado. El archivo nuevo también queda en tu computadora, porque `warehouse.example` no existe. La revisión puede ir en los documentos de tu repositorio de práctica, con el nombre `docs/delivery-review.md`.

Trabaja en este orden. Primero escribe la revisión solo con el archivo. Después ejecuta zizmor y actionlint y compara: ¿qué encontraron que tú no, y qué encontraste solo tú? Al final, escribe el archivo nuevo y ejecuta el verificador. Si empiezas con las herramientas, escribirás su lista y no la tuya.

El depósito acepta la clave en un encabezado, y este es el comando completo que dan sus dueños. Con `--header @-`, curl lee el encabezado de su entrada, así que la clave no está en la dirección ni en la lista de programas de la máquina:

```bash
printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## Qué ve el verificador

```bash
python practice/check.py m09/pipeline-security-review
```

Lee solo el workflow: eventos, permisos, versiones, dependencias, dónde aparece la clave y qué entra en el artefacto. El archivo inicial da 18 problemas. Varios tienen la misma causa, así que el número no mide el peligro.

Solo una persona puede juzgar la revisión, y para eso está la rúbrica. El verificador no ve la configuración del entorno, ni si la clave anterior fue reemplazada. Superarlo no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Alcance | "Esto es mala práctica" | Dice qué se puede leer o cambiar, y quién | Une dos hallazgos que juntos son peores |
| Orden | El orden de las líneas o de la herramienta | Por daño y probabilidad, con el motivo | Tiene algo que el dueño puede hacer en los próximos diez minutos |
| Honestidad | Dice "seguro" o "todo está roto" | Separa lo que se vio de lo que se supuso | Nombra lo que no encontraron las herramientas y lo que se te escapó |
| Archivo nuevo | Repara cada línea y mantiene el diseño | La clave vive en un paso de un job | Explica por qué cada job tiene lo que tiene, y nada más |
| Tono | Culpa al autor | Corto y amable, para alguien con poco tiempo | El dueño puede decidir sin una reunión |

## Extensiones

1. El dueño pregunta: "¿Alguien usó la clave?" ¿Qué puedes mirar, y qué no puedes saber?
2. El equipo extraña los comentarios que creaban un registro. ¿Cómo devuelves eso sin el peligro?
3. ¿Qué le pedirías al depósito, para que ninguna clave tenga que existir durante meses?

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Controlled Deployment](../controlled-deployment/README.es.md)
