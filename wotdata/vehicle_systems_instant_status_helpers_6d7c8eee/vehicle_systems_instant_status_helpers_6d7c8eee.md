# vehicle_systems.instant_status_helpers runtime API

- Module: vehicle_systems.instant_status_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:24Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicle_systems.instant_status_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "InstantStatuses", 
    "absolute_import", 
    "invokeInstantStatusForVehicle", 
    "invokeShotsDoneStatus"
  ]
}

### vehicle_systems.instant_status_helpers.invokeInstantStatusForVehicle

- Kind: function
- Signature: (vehicle, instantStatusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "instantStatusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/instant_status_helpers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.instant_status_helpers.invokeShotsDoneStatus

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/instant_status_helpers.py", 
    "first_line": 19, 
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

- vehicle_systems.instant_status_helpers — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.instant_status_helpers — IMPORTS → InstantStatuses (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:24Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
