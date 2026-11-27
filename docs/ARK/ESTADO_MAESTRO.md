# ARK — Estado maestro en el repositorio Termux

Última consolidación: 2026-11-22
Repositorio operativo: `bladimirhurtado/termux`, rama `main`.

## Regla de continuidad
Antes de crear herramientas nuevas, revisar este documento y los archivos existentes. No repetir extracción del PAK, inventario ni ARK MAP LAB ya ejecutados. Separar evidencia confirmada, candidatos y tareas pendientes. Mantener los originales intactos y trabajar sobre copias.

## Objetivo activo: Redwood 2.0
Mejorar el bosque Redwood existente de The Island, conservando los árboles gigantes, plataformas arbóreas y la identidad del bioma. La especificación funcional está en [REDWOOD_ADAPTACION_V1.md](REDWOOD_ADAPTACION_V1.md).

Intervenciones previstas:
1. Sotobosque y vegetación secundaria en el núcleo de secuoyas.
2. Claros pequeños y orgánicos.
3. Corredores naturales sin destruir árboles estructurales ni colisiones.
4. Transiciones de ribera sin bloquear agua ni cuevas.
5. Laderas y roquedos con distribución coherente.

## Datos ya obtenidos en el trabajo anterior
- PAK Android: `~/ark/pakchunk1-Android.pak`; no volver a extraerlo.
- Inventario existente: `~/ark/01_INVENTARIO/original/pakchunk1-Android_lista.txt`; alrededor de 23.6 mil recursos validados en la revisión anterior.
- Informe ARK MAP LAB y análisis de zonas ya generados; reutilizar sus resultados.
- Spawner Redwood extraído:
  `~/ark/ARK_MAP_LAB/redwood_spawner/CoreBlueprints/Spawners/DinoSpawnEntriesRedwoods.uasset`
  y pareja `.uexp`.
- Inspección previa de cadenas halló 93 cadenas, incluidas propiedades de spawn y nombres de criaturas. Esto NO equivale a decodificar los valores, pesos o límites.
- No se ha localizado todavía el paquete de nivel/foliage con las instancias Redwood y sus transforms.
- No se ha demostrado un serializador compatible con este build de ARK móvil.

## Herramientas existentes y portadas aquí
- `scripts/ark_redwood_instance_decoder.py`: inspector de solo lectura basado en `uasset_read`; procedente del trabajo previo, no es una herramienta nueva duplicada.
- `tests/ark_redwood_preflight.py`: comprueba los insumos locales y el parser.
- `scripts/termux_agent.py`: agente local con tareas permitidas explícitamente; sincronización mejorada para resolver divergencia mediante rebase seguro sin descartar commits.
- `scripts/ark_redwood_local_asset_audit.py`: auditoría de solo lectura de los assets ya extraídos, filtrando candidatos reales sin clasificar todo `.uasset` como malla.
- `scripts/start_termux_agent.sh`: lanzador del agente.
- Guía del puente: [TERMUX_AGENT.md](../TERMUX_AGENT.md).

## Estado honesto
**Hecho en GitHub:** especificación Redwood V1, decoder portado, preflight, agente local con tareas permitidas, pruebas de seguridad y workflow CI. También se publicó `ark_redwood_local_asset_audit-001`, con su script y autorización explícita. El filtro de candidatos fue corregido para evitar un falso positivo masivo.

**Puente:** se confirmó que la rama remota contiene la nueva tarea. La última sincronización local conocida estaba divergente (2 commits locales y 3 remotos); desde entonces se añadieron más commits remotos. El agente antiguo usa `pull --ff-only`, por lo que no puede superar esa divergencia. Se actualizó en GitHub para hacer fetch y rebase seguro, pero el teléfono debe recibir esa versión una vez mediante sincronización manual.

**Hecho en el teléfono:** inventario y extracción anteriores ya existen según la evidencia que el usuario compartió en sesiones previas. La tarea preflight está en cola, pero aún no hay resultado devuelto por el agente.

**Pendiente:** reconciliar una vez la rama local divergente con `git pull --rebase origin main`; el rebase conserva los dos commits locales de resultados. Después el agente actualizado podrá recoger la auditoría pendiente y publicar el JSON. No se ha confirmado aún ejecución de la auditoría en el teléfono. Luego se localizarán paquetes de foliage/instancias y transforms; solo después se diseñará una primera modificación sobre copia.

## Restricciones
- No modificar PAK, UASSET, UEXP, UMAP ni UBULK originales.
- No inventar coordenadas, transforms, pesos de spawn ni referencias.
- No afirmar que una lectura de cadenas equivale a descodificación de propiedades.
- Toda edición futura debe registrar hash original/nuevo, herramienta y versión, y prueba dentro del juego.
- No repetir extracción ni inventario salvo que aparezca una razón técnica demostrable.

## Siguiente paso único
Sincronizar la rama local una vez con `git pull --rebase origin main` (sin reset ni borrado). El agente actualizado resolverá la cola y publicará `results/ark-redwood-local-asset-audit-001.json`. A partir de ese informe, seleccionar paquetes reales para ejecutar `ark_redwood_instance_decoder.py` sobre copias y preparar el primer cambio de vegetación.


## Actualización de continuidad — 2026-11-27
- Leer también `../CONTINUIDAD_MAESTRA.md` antes de continuar en un chat nuevo.
- Se añadió adaptación selectiva de ECC: `AGENTS.md`, `docs/ECC_ADAPTACION.md`, `scripts/ecc_quality_check.py`, `tests/test_ecc_quality.py`; tarea `ecc_repo_quality_audit-001` en cola.
- La lista permitida del agente incluye ahora `ecc_repo_quality_audit`.
- Se actualizó el workflow de GitHub Actions para compilar scripts/tests, ejecutar unittest y la auditoría ECC.
- No hay resultado de la tarea en `results/` ni checks CI visibles en la consulta del 27-11-2026. No marcar como probado.
- La revisión del teléfono, la divergencia local y la ejecución real del agente siguen pendientes de evidencia reciente.
