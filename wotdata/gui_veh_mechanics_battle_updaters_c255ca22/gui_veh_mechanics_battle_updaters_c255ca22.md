# gui.veh_mechanics.battle.updaters runtime API

- Module: gui.veh_mechanics.battle.updaters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:54Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "current_shell_damage_updater", 
    "mechanics", 
    "shooting_updaters", 
    "updaters_common"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters — IMPORTS → gui.veh_mechanics.battle.updaters.current_shell_damage_updater (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters — IMPORTS → gui.veh_mechanics.battle.updaters.mechanics (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters — IMPORTS → gui.veh_mechanics.battle.updaters.shooting_updaters (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters — IMPORTS → gui.veh_mechanics.battle.updaters.updaters_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:54Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 4 relationships.
