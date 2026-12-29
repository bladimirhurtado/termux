# LUNMILA MOBILE LAB — integración del plugin 0.2.0

Fecha: 2026-12-29  
Plugin privado: https://chatgpt.com/plugins/plugins_6b32f9e287408191b32833e8cfa3516a  
Versión confirmada: 0.2.0  
Rama de documentación: `lunmila-mobile-lab-0.2.0` (derivada de `main`)

## Estado verificado

- El plugin privado `lunmila-mobile-lab` fue actualizado a 0.2.0. Su skill ahora describe la arquitectura real del repositorio, las limitaciones del agente local, la allowlist conocida y el protocolo seguro de trabajo.
- El repositorio `bladimirhurtado/termux` existe, es público y la conexión GitHub de ChatGPT tiene permisos de lectura y escritura.
- La rama remota por defecto es `main`; en la consulta de ramas solo apareció `main`. La referencia histórica `recuperacion-ark-20261122` devolvió 404 y no debe usarse sin verificar.
- El repositorio ya contiene el protocolo multiagente, el inventario y el agente local: `docs/COORDINACION_MULTIAGENTE.md`, `docs/INVENTARIO_HERRAMIENTAS.md`, `docs/TERMUX_AGENT.md`, `scripts/termux_agent.py`.
- El agente local ejecuta únicamente tareas incluidas en `ALLOWED_TASKS`, sincroniza con GitHub y publica resultados JSON. No es un shell remoto y no tiene una tarea genérica de instalación de paquetes.
- La documentación actual del agente indica que debe arrancarse localmente en Termux con `bash scripts/start_termux_agent.sh` desde `~/termux`, después de revisar el estado local y confirmar que no está ya activo.

## Arquitectura acordada

1. **ChatGPT y Claude:** leen y actualizan el mismo repositorio GitHub con sus propias conexiones autorizadas. GitHub comparte documentos y evidencias, no memorias privadas, sesiones, credenciales ni acceso físico al teléfono.
2. **Plugin LUNMILA MOBILE LAB:** aporta procedimientos y reglas para mantener el taller. No se presenta como servidor, MCP local ni ejecución remota del teléfono.
3. **Agente Termux:** componente local que debe estar activo en el móvil. Recoge manifiestos de `jobs/pending/`, valida que el nombre de tarea esté en `ALLOWED_TASKS`, ejecuta el script versionado permitido y publica el resultado en `results/`.
4. **Evidencia:** una tarea publicada está solamente **en cola**. Solo un JSON de resultado reciente con estado y código de salida permite afirmar que se ejecutó.
5. **Seguridad:** no se ejecutan comandos arbitrarios recibidos desde GitHub. No se almacenan tokens ni claves en el repositorio. Se preservan los cambios locales; nunca se usa force-push o reset a ciegas.

## Tareas locales conocidas (revalidar contra el código antes de publicar)

- `ark_redwood_preflight`
- `ark_redwood_first_pass`
- `ark_redwood_local_asset_audit`
- `ecc_repo_quality_audit`
- `cli_bridge_discovery`

No agregar una tarea nueva ni solicitar instalación de herramientas a través del agente hasta que exista un script revisado y se incorpore explícitamente a la allowlist y a sus pruebas.

## Lo que aún requiere el teléfono

- Confirmar que el repositorio está clonado en `~/termux` y que el estado local está limpio o que los cambios están preservados.
- Confirmar que Git puede hacer fetch/push desde Termux con credenciales ya configuradas localmente.
- Arrancar el agente local si no está activo.
- Recibir una tarea permitida y comprobar el JSON resultante en `results/`.

ChatGPT no puede arrancar el proceso dentro de Android desde esta conexión GitHub. No se ha desplegado un servidor HTTP, túnel Tailscale ni endpoint remoto; no deben darse por existentes.

## Criterio de terminado

La documentación y el plugin están actualizados. La integración completa ChatGPT/Claude/Termux solo puede declararse operativa después de comprobar: (a) acceso GitHub desde ambos asistentes; (b) agente activo en el teléfono; (c) tarea permitida ejecutada; (d) resultado JSON publicado y leído; (e) cambios concurrentes preservados.

## Historial

- 2026-12-29 — ChatGPT: inspeccionó los manifiestos y skill del plugin; actualizó plugin privado de 0.1.0 a 0.2.0.
- 2026-12-29 — ChatGPT: verificó repositorio, permisos de conexión, rama por defecto y código del agente; creó esta rama de documentación derivada de `main`.
- 2026-12-29 — Pendiente: activar y probar el agente dentro del dispositivo Android. No se afirma ejecución local ni sincronización del teléfono.
