# CLI-Anything ↔ Termux Bridge — technical assessment and implementation plan

Date: 2026-11-27
Upstream: https://github.com/HKUDS/CLI-Anything
Local integration target: https://github.com/bladimirhurtado/termux

## Executive decision

**Build a small, guarded adapter in our existing Termux agent; do not install the full CLI-Anything generator or CLI-Hub on the phone yet.**

CLI-Anything is a framework and catalogue of per-application CLI harnesses. It is not a universal remote-control daemon. It generates/ships a CLI wrapper around a real application's backend or API. Each installed harness has its own requirements and software dependencies.

The bridge can be built now around our existing Python task agent:
GitHub job manifest -> allowlisted task -> allowlisted CLI adapter -> structured JSON result -> GitHub result.
This is the right way to let the agent request supported software operations without allowing arbitrary shell execution.

## Upstream facts checked

- Canonical project: HKUDS/CLI-Anything, public repository, default branch main.
- Current repository metadata reports Apache License 2.0.
- The upstream README describes CLI-Hub (`pip install cli-anything-hub`) for discovery/install/management of individual harnesses.
- Generated harnesses expose subcommands, human output and machine-readable `--json`; the methodology uses unit, end-to-end and installed-command tests.
- The methodology expects Python 3.10+ and commonly Click/pytest, but each harness has its own additional dependencies.
- HARNESS.md says to inspect the target's source/backend, map GUI operations to APIs, model its project data, build inspect commands before mutation commands, and test against the real backend.
- SECURITY.md explicitly warns against `shell=True`, requires argument allowlists, safe escaping and path validation.
- CLI-Hub's meta-skill recommends preflight and installing only the needed capability, not bulk-installing entire matrices.
- Upstream includes harnesses for GIMP, Blender, Kdenlive, Shotcut, Godot and others. The registry entry for UEAtelier describes an Unreal Editor MCP self-extension workbench; it is not an Android Unreal Editor.

## Important compatibility limits

- Existing Termux environment: Android 15, ARM64/aarch64, Debian 13 via proot, Python available. GUI/desktop support is limited; do not assume GIMP, Blender, Unreal Editor, Qt, GPU or display backends work inside proot.
- CLI-Hub is Python-distributed, but that alone does not make every harness mobile-compatible. The real upstream application/backend and its architecture must be available.
- The user's ARK Mobile PAK/UASSET/UEXP/UMAP assets are proprietary compiled/binary game data, not an open-source desktop application source tree. CLI-Anything's GUI-to-CLI generator cannot automatically reverse-engineer these formats or replace our existing ARK parsers.
- Unreal Editor automation (including UEAtelier) belongs on a compatible desktop Unreal Editor host, not directly on this Android phone. A later remote bridge could connect Termux to a trusted PC, but only after the PC service, authentication and network path are explicitly configured.
- Therefore, do not claim that CLI-Anything can directly control every Android app or ARK Mobile. It can provide usable interfaces for applications that have supported backends.

## Proposed architecture

1. **Control plane:** retain current `jobs/pending/*.json` GitHub task queue.
2. **Policy gate:** retain `ALLOWED_TASKS`; add a separate static `ALLOWED_CLI_TOOLS` map. Never accept executable paths, shell snippets or arbitrary argument strings from a job.
3. **Adapter:** Python uses `subprocess.run([absolute_executable, *validated_args], shell=False, timeout=...)`. Validate command schema, argument types, enum choices and canonical paths before execution.
4. **Workspace fence:** all read/write paths must resolve under explicit project roots (e.g. `~/ark_work`, `~/termux/workspace`). Read-only by default. Writes require an operation-specific allowlist and backup.
5. **Output contract:** request JSON mode where supported; parse JSON, cap stdout/stderr and runtime, redact secrets, store structured result with command ID, tool name/version, exit code, duration and artifact hashes.
6. **Audit trail:** write results under `results/`; never store credentials or unrestricted environment dumps.
7. **Human approval:** destructive operations (overwrite, delete, publish, install, modify game assets) remain blocked unless a separate explicit approval mechanism is added.

## Initial implementation scope (safe pilot)

- Phase A: implement only bridge inspection and discovery: list explicitly configured CLIs, resolve their executables, read `--help` / `--version`, report missing dependencies. No installs and no mutations.
- Phase B: add one harmless read-only command from a harness that is proven compatible with Debian ARM64.
- Phase C: add one isolated write operation to a disposable test workspace, with backup and E2E verification.
- Phase D: only then connect further tools or a remote desktop host.

Potential first candidates to evaluate: a lightweight file/data CLI, not Blender/GIMP/Unreal. Existing ARK parsers remain the canonical route for PAK inventory and asset inspection.

## Required tests before enabling execution

- Reject unknown tool names and unknown subcommands.
- Reject shell metacharacters / extra arguments outside the schema.
- Reject path traversal, symlinks escaping workspace, and writes outside workspace.
- Verify timeout, output-size cap, non-zero exit handling and invalid JSON handling.
- Verify no secret values appear in logs/results.
- Test in a disposable directory and confirm no original ARK files are modified.
- Test on the actual Termux ARM64 device; CI on x86_64 is not sufficient evidence of Android compatibility.

## Security notes

- Never use `shell=True`.
- Do not let the GitHub manifest choose a binary path or arbitrary command line.
- Keep executable names and argument schemas in reviewed source code.
- Do not run `pip install`, `cli-hub install`, generated install scripts or upstream hooks automatically from a remote job.
- Pin upstream package/version/commit after a review; inspect dependency tree and license before installation.
- Treat all project files, imported data and CLI output as untrusted.
- Keep all existing ARK originals read-only.

## Implementation status — 2026-11-27

- Added `scripts/cli_bridge_discovery.py`: static candidate registry, executable lookup, `--version`/`--help` probes, JSON report, timeout, output truncation and basic secret redaction.
- Added `cli_bridge_discovery` to the existing agent's `ALLOWED_TASKS`; no arbitrary command or executable path is accepted from a job.
- Added `tests/test_cli_bridge_discovery.py` and extended the task allowlist test.
- Added the job manifest `jobs/pending/cli_bridge_discovery-001.json` for the local Termux agent.
- GitHub Actions is configured for push to `main` and runs compileall plus unittest discovery; the actual run must still be inspected.
- No CLI-Hub or application harness has been installed. No application has been modified.
- **Not yet verified:** test results, GitHub Actions completion, and execution on the user's Android ARM64 Termux. The job only runs if the local agent is active and synchronized.
- Phase B remains blocked until Phase A returns a real device report and the results are reviewed.
