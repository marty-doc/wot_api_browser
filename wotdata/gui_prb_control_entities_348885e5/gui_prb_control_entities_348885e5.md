# gui.prb_control.entities runtime API

- Module: gui.prb_control.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:43Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.prb_control.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "base", 
    "battle_session", 
    "e_sport", 
    "event", 
    "finiDevFunctional", 
    "initDevFunctional", 
    "listener", 
    "mapbox", 
    "maps_training", 
    "random", 
    "ranked", 
    "special_mode", 
    "stronghold", 
    "training", 
    "winback"
  ]
}

### gui.prb_control.entities.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.prb_control.entities.finiDevFunctional

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.initDevFunctional

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/__init__.py", 
    "first_line": 9, 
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

- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.base (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.battle_session (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.e_sport (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.event (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.listener (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.mapbox (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.maps_training (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.random (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.ranked (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.special_mode (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.stronghold (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.training (Runtime module namespace reference)
- gui.prb_control.entities — IMPORTS → gui.prb_control.entities.winback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:43Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 13 relationships.
