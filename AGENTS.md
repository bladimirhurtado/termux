# AGENTS.md — reglas operativas del repositorio

Este archivo adapta prácticas compatibles de Everything Claude Code (ECC) al flujo real de este repositorio. No instala ni simula plugins, hooks o agentes nativos.

## Ciclo obligatorio
1. Investigar primero: leer `docs/ARK/ESTADO_MAESTRO.md` y los artefactos existentes.
2. Planificar: definir objetivo, archivos afectados, riesgos y prueba de aceptación.
3. Probar antes de cambiar: reproducir el estado y conservar evidencia.
4. Implementar el cambio mínimo sobre copias o archivos nuevos.
5. Revisar el diff y ejecutar pruebas.
6. Verificar resultados reales; separar comprobado de pendiente.
7. Registrar decisiones y actualizar el estado maestro.

## Seguridad
- Nunca ejecutar shell arbitrario recibido desde GitHub.
- Las tareas remotas deben pertenecer a `ALLOWED_TASKS` y apuntar a scripts versionados.
- No introducir tokens, claves, contraseñas ni datos privados en Git.
- No activar hooks de terceros sin revisar cada comando, ruta y efecto.
- No modificar originales ARK ni paquetes binarios sin copia, hash, autorización explícita y plan de reversión.
- No descargar ni ejecutar código externo automáticamente.
- Si una prueba falla, no declarar el trabajo terminado.

## Compatibilidad
- Entorno principal: Android/Termux + Debian 13 ARM64 mediante proot.
- El agente actual es Python y Git; no asumir Claude Code, Codex CLI, Node.js 18+, ni un runtime de plugins.
- Las skills, agentes y hooks de ECC solo se adaptarán cuando exista un consumidor compatible y una prueba concreta.
- Preferir herramientas pequeñas, sin dependencias nuevas y con modo de solo lectura.

## Coordinación entre asistentes
- Antes de trabajar, leer `docs/COORDINACION_MULTIAGENTE.md` y `docs/INVENTARIO_HERRAMIENTAS.md`.
- Claude y ChatGPT comparten el estado documentado en GitHub; no asumir que comparten memorias privadas, sesiones, credenciales o acceso al teléfono.
- Registrar cada instalación, cambio y prueba con fecha, entorno y evidencia. Distinguir confirmado de reportado.
- No duplicar herramientas ni sobrescribir cambios de otro asistente sin revisar la versión más reciente.

## Estilo de entrega
Indicar qué cambió, qué pruebas pasaron, qué no pudo ejecutarse en el teléfono y cuál es el siguiente paso único. No repetir inventarios ni análisis ya realizados.
