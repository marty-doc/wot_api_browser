# vehicle_systems.instant_status_helpers runtime API

- Module: vehicle_systems.instant_status_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:28Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicle_systems.instant_status_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true
}

### vehicle_systems.instant_status_helpers.invokeShotsDoneStatus

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:37:28Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
