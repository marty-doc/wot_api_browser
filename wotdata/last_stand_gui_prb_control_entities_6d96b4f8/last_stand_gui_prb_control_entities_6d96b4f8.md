# last_stand.gui.prb_control.entities runtime API

- Module: last_stand.gui.prb_control.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:23Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "absolute_import", 
    "adisp_process", 
    "checkVehicleAbilitiesFull", 
    "pre_queue", 
    "squad", 
    "utils", 
    "vehicleAbilitiesCheck", 
    "vehicles_watcher"
  ]
}

### last_stand.gui.prb_control.entities.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.checkVehicleAbilitiesFull

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.vehicleAbilitiesCheck

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/__init__.py", 
    "first_line": 6, 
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

- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.pre_queue (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.squad (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.vehicles_watcher (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.shared.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:23Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
