# Inventario común de herramientas

Última revisión documental: 2026-12-24
Repositorio: `bladimirhurtado/termux`
Propósito: evitar instalaciones duplicadas y distinguir lo reportado de lo comprobado.

## Estados

- **Confirmado:** existe evidencia reciente y verificable de instalación o prueba.
- **Reportado:** el usuario o un asistente informó que está instalado/configurado, pero este inventario aún no contiene evidencia suficiente.
- **Pendiente:** falta instalar, configurar o probar.
- **Fallido:** se intentó y la prueba no pasó.
- **No instalado:** una comprobación reciente confirmó que no está presente.

## Entorno conocido

| Elemento | Dato documentado | Estado |
|---|---|---|
| Dispositivo | Android 15, ARM64, modelo T517F, aproximadamente 8 GB RAM | Reportado en continuidad previa |
| Terminal | Termux | Reportado en continuidad previa |
| Linux | Debian 13 (trixie) mediante proot-distro, aarch64 | Reportado en continuidad previa |
| Repositorio local | `~/termux` | Reportado en continuidad previa |
| Rama remota | `main` | Confirmado por consulta GitHub 2026-12-24 |
| Agente local | `scripts/termux_agent.py` | Código presente en GitHub; ejecución local pendiente de verificar |

## Herramientas de seguridad e investigación

| Herramienta | Función | Entorno | Estado actual | Evidencia / siguiente paso |
|---|---|---|---|---|
| Shodan | Motor de búsqueda de dispositivos y servicios expuestos en Internet | Integración reportada por el usuario | **Reportado** | Verificar nombre del conector, autenticación y una consulta no invasiva autorizada; nunca publicar API key. |
| Herramienta pronunciada «Altermu» | Identificación pendiente | No confirmado | **Pendiente de identificar** | Confirmar el nombre exacto antes de registrarla como herramienta concreta. |
| PhoneInfoga | Investigación de exposición asociada a números telefónicos | Termux/Debian | **En instalación/verificación según conversación** | Completar checksum, instalación y prueba de versión; registrar salida real. |
| Maigret | Búsqueda de exposición de nombres de usuario | Debian/Termux | **Instalación reportada en conversación anterior; estado actual no verificado** | Comprobar ejecutable y versión antes de reinstalar. |
| Nmap | Descubrimiento y auditoría de redes autorizadas | Pendiente de comprobar | **Pendiente** | Verificar instalación antes de decidir si hace falta instalar. |
| Wireshark / TShark | Análisis de tráfico de red | Pendiente de comprobar | **Pendiente** | Comprobar disponibilidad y compatibilidad ARM64. |
| OWASP ZAP | Pruebas de seguridad de aplicaciones propias/autorizadas | Pendiente de comprobar | **Pendiente** | Evaluar requisitos y compatibilidad antes de instalar. |

## Herramientas del puente y desarrollo

| Componente | Estado | Evidencia |
|---|---|---|
| Agente Termux ↔ GitHub | Código publicado; ejecución en teléfono no confirmada | `scripts/termux_agent.py`, `docs/TERMUX_AGENT.md` |
| CLI bridge discovery | Código y tarea publicados; ejecución ARM64 no confirmada | `scripts/cli_bridge_discovery.py`, `jobs/pending/cli_bridge_discovery-001.json` |
| Auditoría ECC | Código y tarea publicados; resultado local no confirmado | `scripts/ecc_quality_check.py`, `jobs/pending/ecc_repo_quality_audit-001.json` |

## Cómo añadir o actualizar una herramienta

No crear una entrada por simple mención. Primero identificar el nombre exacto y comprobar el entorno. Luego registrar:

1. nombre y función;
2. versión;
3. entorno y ruta del ejecutable;
4. origen/repositorio oficial;
5. método de instalación;
6. prueba de versión y prueba funcional segura;
7. estado, fecha UTC y quién verificó;
8. dependencias, limitaciones y siguiente paso.

No guardar claves ni valores de credenciales. Registrar solo, por ejemplo, `SHODAN_API_KEY configurada localmente: sí/no/no verificado`.

## Historial

### 2026-12-24 — ChatGPT
- Consultó GitHub y confirmó que `bladimirhurtado/termux` existe, es público, la rama por defecto es `main` y la conexión tiene permisos de lectura y escritura.
- Inspeccionó el protocolo, el agente y las tareas pendientes.
- Shodan y «Altermu» se mantienen como reportados/no identificados, no como instalaciones verificadas en el dispositivo.
- No se ejecutó ninguna orden en Android ni se afirmó sincronización local.
