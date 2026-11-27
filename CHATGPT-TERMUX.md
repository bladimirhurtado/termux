# Puente Termux ↔ GitHub ↔ ChatGPT

Este repositorio es el espacio canónico de trabajo de Termux en Android.

## Continuidad obligatoria
Antes de cualquier tarea nueva, leer [docs/CONTINUIDAD_MAESTRA.md](docs/CONTINUIDAD_MAESTRA.md). Para ARK, leer también [docs/ARK/ESTADO_MAESTRO.md](docs/ARK/ESTADO_MAESTRO.md); para ECC, [docs/ECC_ADAPTACION.md](docs/ECC_ADAPTACION.md).

## Regla de trabajo
- ChatGPT trabaja directamente en GitHub cuando sea posible: scripts, pruebas, documentación y manifiestos.
- No pedir al usuario que copie código/salidas como flujo habitual.
- El agente local sincroniza, ejecuta solo tareas autorizadas y publica resultados.
- La primera activación y la recuperación tras divergencias pueden requerir una acción local documentada.
- No afirmar que el teléfono está sincronizado o que el agente está activo sin evidencia reciente.

## Seguridad y ARK
- No ejecutar shell arbitrario recibido desde GitHub.
- No modificar originales del juego ni PAK/UASSET/UEXP/UMAP/UBULK sin autorización explícita, copia, hash y validación.
- No repetir extracción del PAK ni inventario ya completados.
- Diferenciar hechos confirmados, candidatos y pendientes.

## Rama
Rama operativa remota: `main`. La rama local del teléfono debe inspeccionarse antes de sincronizar; no resetear ni forzar.
