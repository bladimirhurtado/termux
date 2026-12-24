# CONTINUIDAD MAESTRA — ChatGPT / Termux / ARK

Última actualización: 2026-11-27
Repositorio canónico: https://github.com/bladimirhurtado/termux
Rama de trabajo publicada: `main`
Propósito: conservar decisiones, evidencias y siguientes pasos entre conversaciones. Este documento prevalece sobre resúmenes antiguos cuando sus fechas sean posteriores.

## Reglas no negociables del usuario
- No empezar de cero ni repetir trabajo ya terminado.
- Ir al grano; comandos cortos y ejecutables cuando sea imprescindible pedir una acción local.
- Distinguir hechos confirmados, estimaciones y pendientes. Nunca inventar resultados.
- Preservar archivos originales; trabajar sobre copias y con hashes cuando se editen assets.
- No resetear, borrar, forzar push ni rebasear a ciegas una rama divergente.
- Preferir ejecutar directamente en GitHub/Termux cuando sea posible; no trasladar al usuario tareas que pueden hacerse con herramientas conectadas.
- En ARK, no volver a extraer el PAK ni rehacer inventarios ya validados.

## Entorno del usuario conocido
- Android 15, dispositivo ARM64 T517F, 8 GB RAM.
- Termux con Debian 13 (trixie) por proot-distro; arquitectura aarch64.
- Proyecto local conocido: `~/termux`; ARK en `~/ark`.
- Craft Anything 0.5.0-1, Java 21, Apktool 2.7.0, JADX 1.5.6, ADB sin dispositivos conectados en la última revisión.
- GitHub CLI no estaba instalado en una revisión anterior; el puente utiliza Git directamente.
- Conectividad y electricidad inestables en Cuba: evitar flujos que dependan de largas sesiones o descargas grandes.
- No asumir que el teléfono está sincronizado con el último commit ni que el agente está corriendo.

## Arquitectura Termux ↔ GitHub
- Agente: `scripts/termux_agent.py`.
- Lanzador: `scripts/start_termux_agent.sh`.
- Documentación: `docs/TERMUX_AGENT.md`, `CHATGPT-TERMUX.md`.
- El agente consume JSON desde `jobs/pending/`, ejecuta únicamente claves de `ALLOWED_TASKS`, escribe resultados en `results/`, mueve tareas a `jobs/completed/` y publica commits.
- No ejecuta shell arbitrario enviado desde GitHub.
- Requiere una activación local inicial y credenciales Git no interactivas. GitHub no puede arrancar procesos en Android por sí solo.
- Intervalo por defecto: 90 segundos (mínimo 30).
- Tareas permitidas conocidas en la última lectura: `ark_redwood_preflight`, `ark_redwood_first_pass`, `ark_redwood_local_asset_audit`, `ecc_repo_quality_audit`.

## ECC — Everything Claude Code
Fuente: https://github.com/affaan-m/ECC
- Adaptación selectiva publicada en `AGENTS.md` y `docs/ECC_ADAPTACION.md`.
- Se adoptaron prácticas universales: investigar, planificar, probar, cambio mínimo, revisar diff, verificar y registrar.
- Auditoría de solo lectura: `scripts/ecc_quality_check.py`; prueba: `tests/test_ecc_quality.py`.
- Lista de tareas y prueba de allowlist actualizadas para añadir `ecc_repo_quality_audit`.
- Workflow CI: `.github/workflows/termux-ark-checks.yml`, compila, ejecuta unittest y auditoría ECC.
- No instalar catálogo entero de skills/agentes/hooks ni activar hooks externos sin comprobar runtime, permisos y efectos. AgentShield y CLI Claude/Codex siguen sin validación de compatibilidad.
- Manifiesto de tarea creado: `jobs/pending/ecc_repo_quality_audit-001.json`.
- **Estado de verificación al 2026-11-27:** los archivos y commits están publicados en GitHub. El estado de checks del commit consultado devolvió una lista vacía y no aparecieron workflow runs en la consulta disponible. No hay evidencia de que CI haya ejecutado ni de que el teléfono haya sincronizado/ejecutado la tarea. No marcar como aprobado hasta leer `results/ecc_repo_quality_audit-001.json` y comprobar checks.

## ARK MAP LAB — base histórica que no debe repetirse
- Objetivo general: reconstruir/estudiar ARK Mobile 2.0 antiguo; mapa primero (niveles, terreno, geometría, biomas, agua, cuevas/POI, spawns, dependencias y rendimiento), luego criaturas y jugador.
- PAK conocido: `pakchunk1-Android.pak`; inventario `pakchunk1-Android_lista.txt`; mount `../../../ShooterGame/Content/PrimalEarth/`.
- Inventario previo: 23,609 archivos; ARK MAP LAB 23,611 recursos únicos; PAK 460,468,964 bytes; índice no cifrado; 22,690 comprimidos y 919 sin comprimir; 0 archivos cifrados; total real estimado 800.07 MB.
- Candidatos ARK MAP LAB v0.1.0: 1,738; niveles 0, terrain 82, biomes 44, water 116, vegetation 116, caves+POI 260, spawns 122, materials 850, performance 270.
- Estos son resultados históricos de las sesiones anteriores, no una nueva verificación del contenido local en esta fecha.

## ARK Redwood 2.0 — objetivo activo
- Mejorar el bosque Redwood de The Island conservando secuoyas gigantes, plataformas, identidad visual, colisiones y zonas importantes.
- Ideas aprobadas: sotobosque, claros pequeños naturales, corredores entre árboles, transiciones de ribera y vegetación en laderas/roquedos.
- No confundir assets de Diplodocus/Megalodon con prueba de presencia visual en el mapa.
- Spawner ya identificado: `DinoSpawnEntriesRedwoods.uasset` + `.uexp`; 29 candidatos en la revisión anterior.
- El spawner de fauna no es evidencia de instancias de foliage. Hace falta localizar el paquete real de nivel/foliage y transforms.
- Herramienta existente: `scripts/ark_redwood_instance_decoder.py`; no duplicarla.
- Herramientas: `tests/ark_redwood_preflight.py`, `scripts/ark_redwood_first_pass.py`, `scripts/ark_redwood_local_asset_audit.py`.
- No hay todavía evidencia confirmada de una decodificación válida de transforms ni de una edición probada dentro del juego.
- Estado anterior documentado: revisar `docs/ARK/ESTADO_MAESTRO.md`; reconciliación de la rama local del teléfono fue pendiente y no debe asumirse resuelta.

## Otros trabajos que conservar
- Proyecto anterior `bladimirhurtado/bladi3ai`, local conocido `~/bladi3ai`, rama `ark/zone-relations-redwood-prototype`; decoder commits históricos `c5ad52f`, `dae88f2`, `6d4c8d4`; no sobrescribir ni duplicar sin comparar.
- Estudio de cuevas ARK: referencia elegida por el usuario es la cueva Yeti no acuática. Conservar hallazgos de assets: BlockingVolumeMesh, componentes CrystalHarvest/RockHarvest, spawners de cuevas, Yeti_Character_BP, Yeti_AIController_BP, ExplorerChest_Rockwell, loot sets CaveDrop T1/T2, buffs de agua. La investigación debe continuar sobre archivos concretos y no volver a empezar.
- La carta profesional del usuario: logo oficial de Salud en parte superior izquierda, fecha a la derecha, cuño personal en escala de grises; el usuario indicó que ese cuño debe reutilizarse en futuras cartas. Mantener el artefacto original y revisar antes de sustituir.

## Protocolo para iniciar cualquier chat nuevo
1. Leer este archivo primero.
2. Leer `docs/ARK/ESTADO_MAESTRO.md` y `docs/ECC_ADAPTACION.md` según el trabajo.
3. Revisar commits recientes, estado CI, `jobs/pending/`, `jobs/completed/` y `results/`.
4. No repetir trabajos si existe evidencia suficiente.
5. Actualizar este archivo y los estados específicos después de cada hito.

## Próximos pasos pendientes
1. Verificar si el teléfono sincronizó `main` sin reset ni pérdida de commits locales.
2. Confirmar que el agente Termux está activo; si no, seguir el procedimiento documentado sin reiniciar trabajo local.
3. Esperar/ejecutar la tarea `ecc_repo_quality_audit-001` y leer su JSON de resultado.
4. Conseguir evidencia de ejecución CI; si Actions no se dispara, diagnosticar permisos/configuración sin afirmar que pasó.
5. Resolver estado local divergente con inspección y copia de seguridad antes de cualquier integración; nunca usar reset/force.
6. Continuar Redwood desde la auditoría de assets existentes y localizar paquetes de foliage/instancias; no editar originales.


## Revisión de pendientes — 2026-11-27 (seguimiento)
- Se volvió a leer este documento y se inspeccionaron en `main` el agente, la allowlist, la auditoría ECC, sus pruebas, el manifiesto y el workflow.
- El manifiesto `jobs/pending/ecc_repo_quality_audit-001.json` sigue presente; `results/ecc_repo_quality_audit-001.json` todavía no existe. La auditoría en Termux no está demostrada.
- El workflow contiene disparadores `push` y `pull_request` sobre `main`, y ejecuta compileall, unittest y la auditoría ECC. La consulta de estado de checks del commit conocido no devolvió estados; el endpoint disponible para runs solo devuelve ejecuciones asociadas a PR, por lo que no permite confirmar las ejecuciones por push.
- No hay una acción GitHub disponible en la conexión actual para despachar manualmente un workflow ni para iniciar el agente Android. No se afirma que CI o el teléfono hayan ejecutado pruebas.
- Próxima verificación local: inspeccionar primero `git status`, `git log --oneline --decorate -8` y `git rev-list --left-right --count HEAD...origin/main`; hacer copia de seguridad de commits/cambios locales antes de integrar. No usar reset, force ni rebase a ciegas.


## CLI-Anything — evaluación de puente (2026-11-27)
- Repositorio upstream identificado: https://github.com/HKUDS/CLI-Anything (licencia Apache-2.0 según metadata GitHub consultada).
- Es un framework/catálogo de harnesses CLI por aplicación, con salida JSON y pruebas; no es un control remoto universal ni un daemon que por sí solo controle cualquier software.
- Evaluación técnica y arquitectura segura guardadas en `docs/CLI_ANYTHING_BRIDGE.md`.
- Decisión: no instalar CLI-Hub ni paquetes de harness todavía. Primero crear fase A de descubrimiento de solo lectura en el agente existente.
- Límites: cada harness requiere backend real y dependencias propias; apps gráficas pesadas pueden no funcionar en Android/proot. UEAtelier está orientado a Unreal Editor en host compatible, no Android.
- ARK Mobile PAK/UASSET/UEXP/UMAP son datos binarios propietarios; CLI-Anything no sustituye nuestros parsers existentes ni descifra/edita esos formatos automáticamente.
- Fase A implementada en `scripts/cli_bridge_discovery.py`; tarea `cli_bridge_discovery` añadida a `ALLOWED_TASKS`; pruebas en `tests/test_cli_bridge_discovery.py` y allowlist test actualizado.
- Manifiesto `jobs/pending/cli_bridge_discovery-001.json` publicado para que lo recoja el agente local.
- La Fase A solo consulta `--help`/`--version` de ejecutables con nombres fijados en el código; no instala ni escribe en proyectos. Usa `shell=False`, timeout y salida truncada.
- **Pendiente de prueba real:** aún no hay resultado JSON del teléfono ni confirmación de GitHub Actions. No avanzar a Fase B hasta revisar ambos.


## Coordinación Claude + ChatGPT — 2026-12-24
- Se creó `docs/COORDINACION_MULTIAGENTE.md` como protocolo común de consulta, registro, resolución de conflictos y seguridad.
- Se creó `docs/INVENTARIO_HERRAMIENTAS.md` como inventario único, separando herramientas confirmadas de las reportadas y pendientes de verificar.
- `AGENTS.md` y `CHATGPT-TERMUX.md` ahora exigen consultar esos dos documentos antes de trabajar.
- El repositorio remoto `bladimirhurtado/termux` fue consultado mediante la conexión GitHub: rama por defecto `main`; permisos de lectura y escritura disponibles para esta conexión.
- El agente `scripts/termux_agent.py` existe en GitHub y usa una allowlist de tareas. Esto no demuestra que esté activo en Android.
- En `jobs/pending/` hay seis manifiestos visibles en esta revisión. No se añadieron tareas nuevas para evitar duplicar o interferir con trabajos pendientes.
- Shodan y la herramienta pronunciada «Altermu» quedan como reportados/no identificados; PhoneInfoga queda pendiente de completar su instalación y prueba. Ver el inventario para el detalle.
- **Estado:** documentos publicados; coordinación real entre ambos asistentes y sincronización del teléfono aún pendientes de prueba. Cada asistente debe disponer de acceso al repositorio y consultar/actualizar estos archivos.
