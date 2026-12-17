# ResearchErrors runtime API

- Module: ResearchErrors
- Status: needs_review
- Last researched (UTC): 2026-12-17T13:16:01Z
- Symbols: 0
- Resources: 0

## Runtime symbols

## Resource inventory

No resource paths recorded yet.

## Findings

- Research operation REPL failed for runtime_inventory: Traceback (most recent call last):
  File "D:\Denis\github\wot_api_browser\wot_api_browser\include\research_workers.py", line 1417, in run
    self._scan_structural_registries()
  File "D:\Denis\github\wot_api_browser\wot_api_browser\include\research_workers.py", line 989, in _scan_structural_registries
    json_path = os.path.join(directory, _safe_id(registry_path) + '.json')
NameError: global name '_safe_id' is not defined


## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:16:01Z | runtime_error | REPL failed for runtime_inventory
