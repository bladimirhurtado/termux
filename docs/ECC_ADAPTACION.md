# Adaptación de Everything Claude Code (ECC)

Fuente oficial: https://github.com/affaan-m/ECC
Licencia declarada por el proyecto: MIT. Consultar siempre la licencia y los avisos de la revisión concreta antes de copiar componentes.

## Resultado de compatibilidad

ECC es un conjunto de flujos y componentes para distintos agentes de programación. No equivale a una aplicación autónoma ni puede instalarse íntegramente dentro del agente Python de Termux.

| Componente ECC | Decisión en este repositorio | Motivo |
|---|---|---|
| Planificar-investigar-probar-implementar-revisar-verificar | Adaptado en `AGENTS.md` | Compatible con cualquier flujo de trabajo |
| Skills Markdown | Adaptación selectiva futura | El agente Termux no tiene un cargador de skills |
| Agentes especializados | No instalados | Requieren un harness que los descubra y ejecute |
| Hooks | No instalados | Ejecutan procesos locales; requieren revisión y runtime compatible |
| Memoria/instincts | Adaptados como documentación de continuidad | No se debe fingir memoria automática |
| AgentShield | No instalado todavía | Requiere revisar versión, runtime, dependencias y alcance de escaneo |
| Integración Codex/Claude | No activada | No se ha confirmado que esos CLI estén instalados en el dispositivo |
| Skills de TDD, seguridad y revisión | Convertidas en reglas y pruebas del repositorio | Se ejecutan con Python/unittest y GitHub Actions |

## Cambios implementados
- Reglas operativas compatibles en `AGENTS.md`.
- Esta matriz para impedir instalaciones duplicadas o falsas afirmaciones de compatibilidad.
- Auditoría local de calidad del repositorio mediante tarea explícita del agente Termux.
- Pruebas que verifican que la lista de tareas permitidas coincide con la implementación.

## Límites importantes
- No se copió el catálogo completo de ECC (agentes, skills, comandos y hooks) porque eso no haría que Termux pudiera ejecutarlos.
- No se activaron hooks: algunos pueden ejecutar comandos locales automáticamente.
- No se instalaron paquetes npm ni se añadieron dependencias al dispositivo.
- El contenido oficial de ECC puede cambiar; revisar la matriz de soporte y la versión publicada antes de ampliar la adaptación.

## Verificación
Ejecutar en el repositorio:

```bash
python -m compileall -q scripts tests
python -m unittest discover -s tests -v
python scripts/ecc_quality_check.py
```

La auditoría remota puede ejecutarse desde el agente Termux mediante la tarea `ecc_repo_quality_audit`. La publicación de este archivo en GitHub no demuestra que el teléfono ya lo haya sincronizado ni ejecutado.


## Revisión de la fuente upstream (2026-11-27)
La revisión web más reciente describe ECC como un sistema de optimización de harness, no como un paquete plano de prompts. El repositorio upstream declara soporte para Claude Code, Codex, OpenCode, Cursor y otros entornos; su manifiesto `agent.yaml` muestra versión `2.2.3`. Las superficies de instalación y hooks dependen del harness: no deben suponerse intercambiables. Referencias: https://github.com/affaan-m/ECC y https://github.com/affaan-m/ECC/blob/main/agent.yaml.

La documentación actual upstream recomienda elegir una sola vía de instalación por harness para evitar duplicar skills, comandos, hooks y configuración. Codex dispone de un plugin nativo; el flujo antiguo de sincronización manual está marcado como opción heredada. Esto refuerza la decisión de no copiar archivos manualmente a ciegas en este agente Python.

La adaptación de este repositorio sigue siendo deliberadamente independiente del harness. No se ha instalado ECC 2.2.3, no se ha ejecutado su instalador y no se ha validado ningún plugin nativo en el dispositivo. La siguiente evaluación deberá revisar los requisitos de Node/CLI y seleccionar solo componentes realmente ejecutables en Termux/Debian ARM64.

No reutilizar los conteos antiguos de skills/agentes/comandos como si fueran actuales: el catálogo y los nombres cambian entre versiones.
