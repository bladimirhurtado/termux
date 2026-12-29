# Puente Termux ↔ GitHub ↔ ChatGPT

Este repositorio es el espacio canónico de trabajo de Termux en Android.

## Continuidad obligatoria
Antes de cualquier tarea nueva, leer [COORDINACION_MULTIAGENTE.md](docs/COORDINACION_MULTIAGENTE.md), [INVENTARIO_HERRAMIENTAS.md](docs/INVENTARIO_HERRAMIENTAS.md) y [CONTINUIDAD_MAESTRA.md](docs/CONTINUIDAD_MAESTRA.md). Para ARK, leer también [docs/ARK/ESTADO_MAESTRO.md](docs/ARK/ESTADO_MAESTRO.md); para ECC, [docs/ECC_ADAPTACION.md](docs/ECC_ADAPTACION.md). Para el flujo de trabajo del plugin, leer [docs/LUNMILA_MOBILE_LAB_PLUGIN.md](docs/LUNMILA_MOBILE_LAB_PLUGIN.md).

## Regla de trabajo
- ChatGPT trabaja directamente en GitHub cuando sea posible: scripts, pruebas, documentación y manifiestos.
- Claude debe consultar y actualizar los mismos documentos cuando tenga acceso al repositorio.
- No pedir al usuario que copie código/salidas como flujo habitual.
- El agente local sincroniza, ejecuta solo tareas autorizadas y publica resultados.
- La primera activación y la recuperación tras divergencias pueden requerir una acción local documentada.
- No afirmar que el teléfono está sincronizado o que el agente está activo sin evidencia reciente.
- Distinguir instalaciones confirmadas de herramientas reportadas pero aún no verificadas.
- El plugin Lunmila Mobile Lab guía estos flujos, pero no es un daemon ni un shell remoto: ver su documento de integración y exigir un resultado en `results/` para confirmar ejecución local.

## Seguridad y ARK
- No ejecutar shell arbitrario recibido desde GitHub.
- No modificar originales del juego ni PAK/UASSET/UEXP/UMAP/UBULK sin autorización explícita, copia, hash y validación.
- No repetir extracción del PAK ni inventario ya completados.
- Diferenciar hechos confirmados, candidatos y pendientes.
- No guardar secretos, API keys ni credenciales en el repositorio.

## Rama
Rama operativa remota: `main`. La rama local del teléfono debe inspeccionarse antes de sincronizar; no resetear ni forzar.
