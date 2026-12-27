# Broken Workflow Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Encontrar y corregir todos los defectos plantados en un workflow.

**Nivel:** Junior · **Tiempo:** 2-3 horas · **Antes:** [Funciones de estado y limpieza](../../modules/m02/status-functions-and-cleanup/README.es.md)

## Contexto

Cada mañana, la persona del mostrador del taller mira una tabla: ¿pasaron las pruebas, y funciona la API? El workflow que la escribe lo cambiaron cuatro personas en una semana. Ahora no hay ninguna tabla, y cada persona dice que su cambio era correcto.

El archivo tiene 11 defectos. Algunos detienen el archivo entero, algunos esconden a otros, y algunos dejan todo en verde. Estos son tres logs reales de act, acortados. El primero viene del archivo tal como está:

```text
Error: workflow is not valid. 'morning.yml': yaml: line 4: did not find expected ',' or ']'
```

El segundo apareció después de reparar los tres defectos que detienen el archivo:

```text
[Morning check/tests] 🏁  Job succeeded
[Morning check/api  ]   ✅  Success - Main Start the API
[Morning check/api  ]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Morning check/api  ]   ❌  Failure - Main Wait until it answers
[Morning check/api  ] 🏁  Job failed
```

Para el tercero se repararon dos más, y alguien rompió una regla del stock a propósito:

```text
[Morning check/tests]   | FAILED (failures=3)
[Morning check/tests]   ✅  Success - Main Run the tests
[Morning check/tests] 🏁  Job succeeded
```

## Requisitos

1. Los tres jobs corren en cada pull request y en cada push a `main`.
2. `tests` queda en rojo cuando falla una prueba, y entrega la versión del código al job siguiente.
3. `api` inicia Stockline en el puerto 8097, compara la versión, registra dos movimientos y compara el stock. Muestra el log de la API solo después de una falla, y siempre detiene la API.
4. `report` siempre escribe la tabla, y solo queda en verde cuando los dos jobs son un éxito.
5. Repara, no reescribas: conserva los jobs, los pasos y su orden, para que quien revisa lea un diff pequeño.
6. Lleva un diario con una línea por defecto: la evidencia, la causa, la reparación y lo que se hizo visible después.

## Inicio

Abre [morning.yml](../../practice/m09/broken-workflow-repair/start/morning.yml). Léelo una vez de arriba abajo y marca lo que sospechas, sin el verificador. Después repara en el orden de un caso real: primero lo que detiene el archivo, después el primer paso en rojo, y al final los pasos que están en verde por el motivo equivocado.

El archivo reparado va en `.github/workflows/morning.yml` de tu repositorio de práctica, por pull request. Para encontrar el último grupo, rompe Stockline en una rama y mira qué jobs lo notan.

## Qué ve el verificador

```bash
python practice/check.py m09/broken-workflow-repair
```

```text
Checking practice/m09/broken-workflow-repair/start/morning.yml
problem: line 5: this list is not supported: [main
Result: 1 problem(s).
```

Un problema, no 11: un archivo que no se puede leer no tiene jobs que revisar. Después de reparar esa línea, el verificador da el resto, y un número que crece es progreso. Acepta una reparación por defecto, la más simple. No lee tu diario, y superarlo no demuestra que un workflow sea seguro.

## Rúbrica

| Criterio | Debe mejorar | Bueno | Excelente |
|---|---|---|---|
| Lectura antes de la herramienta | Empezó por el verificador | Encontró sin ayuda al menos cinco defectos | Encontró los que dejan la ejecución en verde |
| Orden | Reparó de arriba abajo | Siguió la evidencia, un grupo a la vez | Dice qué defecto escondía a cuál |
| Tamaño de la reparación | Reescribió jobs o quitó una comprobación | Un cambio pequeño por defecto | Cada cambio tiene su motivo en el pull request |
| Prueba | Una ejecución en verde | Una en verde, y una en rojo con Stockline roto | Un ejemplo en rojo para las pruebas, la API y la tabla |

## Extensiones

1. ¿Cuáles de los 11 encontraría actionlint, y cuáles no encontraría nadie mirando solo el color de la ejecución?
2. Cuatro personas cambiaron el archivo en una semana. Propón una regla para el equipo que habría evitado la mayor parte de esto, y di cuánto cuesta.

Compara con la [solución](solution/README.es.md).

---

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md) · [Anterior: Two-System Matrix](../two-system-matrix/README.es.md) · [Siguiente: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.es.md)
