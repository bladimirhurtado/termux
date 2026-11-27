# Agente Termux ↔ GitHub

## Objetivo
Permitir que ChatGPT publique tareas declarativas en este repositorio y que Termux las recoja, ejecute tareas locales autorizadas y devuelva resultados a GitHub.

## Límite de activación
GitHub no puede iniciar procesos dentro de un teléfono Android. El agente debe arrancarse localmente y Android debe permitir que siga activo. El agente sincroniza automáticamente cada 90 segundos (mínimo 30).

## Activación
Desde Termux, dentro de `~/termux`:

```bash
bash scripts/start_termux_agent.sh
```

No ejecutes esto a ciegas si el agente ya está activo: el lanzador comprueba el PID. Requiere Python, Git, remoto `origin` funcional y credenciales Git locales no interactivas.

## Flujo
1. ChatGPT crea un manifiesto JSON en `jobs/pending/`.
2. El agente sincroniza con GitHub y acepta solo nombres incluidos en `ALLOWED_TASKS`.
3. Ejecuta el script versionado correspondiente; nunca interpreta shell remoto.
4. Guarda JSON en `results/`, mueve el manifiesto a `jobs/completed/`, crea commit y publica.
5. ChatGPT lee el resultado desde GitHub.

## Seguridad y preservación
- No ejecutar comandos arbitrarios recibidos desde GitHub.
- No borrar ni resetear commits locales.
- Si hay divergencia, inspeccionar primero; el rebase seguro del agente aborta sin descartar commits si hay conflicto.
- El agente publica únicamente `jobs` y `results`.
- No modificar originales ARK (PAK/UASSET/UEXP/UMAP/UBULK) sin copia, hashes, revisión y autorización explícita.

## Tareas permitidas conocidas
- `ark_redwood_preflight`
- `ark_redwood_first_pass`
- `ark_redwood_local_asset_audit`
- `ecc_repo_quality_audit`
- `cli_bridge_discovery` (solo lectura; `scripts/cli_bridge_discovery.py`)

La lista real y sus rutas están en `scripts/termux_agent.py`; verificarla antes de ampliar.

## Estado al 2026-11-27
La tarea `ecc_repo_quality_audit-001` está publicada en `jobs/pending/`. No hay resultado JSON confirmado en `results/` en esta revisión. La consulta de estado del último commit devolvió cero checks y no mostró workflow runs; por tanto CI y ejecución en el teléfono siguen pendientes. Consultar [CONTINUIDAD_MAESTRA.md](CONTINUIDAD_MAESTRA.md) y [ECC_ADAPTACION.md](ECC_ADAPTACION.md).

## Persistencia tras reinicios
Termux:Boot no está confirmado como instalado. No asumir arranque automático tras reiniciar Android.
