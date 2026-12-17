# cgf_events.shot_event runtime API

- Module: cgf_events.shot_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:12Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### cgf_events.shot_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "absolute_import", 
    "game_events", 
    "postVehicleShotEvent"
  ]
}

### cgf_events.shot_event.postVehicleShotEvent

- Kind: function
- Signature: (entityGo, gunGO, gunIndex, shellType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "entityGo", 
      "gunGO", 
      "gunIndex", 
      "shellType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/shot_event.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_events.shot_event — IMPORTS → CGF (Runtime module namespace reference)
- cgf_events.shot_event — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:12Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
