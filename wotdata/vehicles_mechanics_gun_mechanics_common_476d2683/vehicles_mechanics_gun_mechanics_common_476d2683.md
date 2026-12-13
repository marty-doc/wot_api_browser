# vehicles.mechanics.gun_mechanics.common runtime API

- Module: vehicles.mechanics.gun_mechanics.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IGunMechanicComponent", 
    "absolute_import", 
    "mechanic_interfaces"
  ]
}

### vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common — IMPORTS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
