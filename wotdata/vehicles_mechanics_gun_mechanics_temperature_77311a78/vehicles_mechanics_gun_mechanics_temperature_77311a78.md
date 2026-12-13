# vehicles.mechanics.gun_mechanics.temperature runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:44Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "common", 
    "heating_zones_gun", 
    "overheat_gun", 
    "temperature_gun"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.temperature — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.common (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:44Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 4 relationships.
