# Level 1 — WorldOfTanks.exe

Level entry point for process identity, executable path reported by the embedded runtime, client build constants and platform evidence.

## Canonical evidence topics

- [`00_runtime_environment/02_client_build`](../00_runtime_environment/02_client_build/topic.md)
- [`00_runtime_environment/05_process_environment`](../00_runtime_environment/05_process_environment/topic.md)

The current live scan records executable/process metadata reported by Python. It does not independently open or parse `WorldOfTanks.exe`; do not interpret reported `sys.executable` as independent OS verification.
