# frontline runtime API

- Module: frontline
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:59Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### frontline

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "FLReplayController", 
    "absolute_import", 
    "constants", 
    "frontline_account_settings", 
    "gui", 
    "invalidateVehicleMarkerState", 
    "isAvatarReady", 
    "isPlayerAvatar"
  ]
}

### frontline.invalidateVehicleMarkerState

- Kind: function
- Signature: (entity, vehData, markerData, state, stateCallBack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "entity", 
      "vehData", 
      "markerData", 
      "state", 
      "stateCallBack"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.isAvatarReady

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- frontline — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline — IMPORTS → frontline.FLReplayController (Runtime module namespace reference)
- frontline — IMPORTS → frontline.constants (Runtime module namespace reference)
- frontline — IMPORTS → frontline.frontline_account_settings (Runtime module namespace reference)
- frontline — IMPORTS → frontline.gui (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:59Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
