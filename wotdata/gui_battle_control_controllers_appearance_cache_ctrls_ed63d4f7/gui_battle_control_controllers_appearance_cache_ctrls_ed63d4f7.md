# gui.battle_control.controllers.appearance_cache_ctrls runtime API

- Module: gui.battle_control.controllers.appearance_cache_ctrls
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:00Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.appearance_cache_ctrls

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "default_appearance_cache_ctrl", 
    "event_appearance_cache_ctrl", 
    "getWholeVehModels", 
    "itervalues", 
    "maps_training_appearance_cache_ctrl", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.getWholeVehModels

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.appearance_cache_ctrls — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls — IMPORTS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls — IMPORTS → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls — IMPORTS → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:00Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 5 relationships.
