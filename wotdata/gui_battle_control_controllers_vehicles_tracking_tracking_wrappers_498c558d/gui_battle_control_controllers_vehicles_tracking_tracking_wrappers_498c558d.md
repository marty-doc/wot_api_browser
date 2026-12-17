# gui.battle_control.controllers.vehicles_tracking.tracking_wrappers runtime API

- Module: gui.battle_control.controllers.vehicles_tracking.tracking_wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:41Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicles_tracking.tracking_wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "hasVehiclesTrackingCtrl", 
    "operator", 
    "typing", 
    "wraps"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_wrappers.hasVehiclesTrackingCtrl

- Kind: function
- Signature: (ctrlName=vehiclesTrackingCtrl, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctrlName", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "vehiclesTrackingCtrl", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_wrappers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.battle_control.controllers.vehicles_tracking.tracking_wrappers — IMPORTS → operator (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_wrappers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:41Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
