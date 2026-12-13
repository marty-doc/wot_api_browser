# last_stand.gui.prb_control.entities runtime API

- Module: last_stand.gui.prb_control.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:23Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "callable": true
}

### last_stand.gui.prb_control.entities.checkVehicleAbilitiesFull

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.prb_control.entities.vehicleAbilitiesCheck

- Kind: function
- Signature: (func)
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

- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.pre_queue (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.squad (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.prb_control.entities.vehicles_watcher (Runtime module namespace reference)
- last_stand.gui.prb_control.entities — IMPORTS → last_stand.gui.shared.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:23Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
