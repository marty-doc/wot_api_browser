# frontline.constants runtime API

- Module: frontline.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:34Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### frontline.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "aliases", 
    "common", 
    "invalidateVehicleMarkerState", 
    "isAvatarReady", 
    "isPlayerAvatar"
  ]
}

### frontline.constants.invalidateVehicleMarkerState

- Kind: function
- Signature: (entity, vehData, markerData, state, stateCallBack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.constants.isAvatarReady

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.constants.isPlayerAvatar

- Kind: function
- Signature: ()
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

- frontline.constants — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.constants — IMPORTS → frontline.constants.aliases (Runtime module namespace reference)
- frontline.constants — IMPORTS → frontline.constants.common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:34Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
