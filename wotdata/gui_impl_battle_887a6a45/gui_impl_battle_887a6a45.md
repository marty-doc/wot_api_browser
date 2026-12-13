# gui.impl.battle runtime API

- Module: gui.impl.battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:31Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### gui.impl.battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "battle_notifier", 
    "battle_page", 
    "prebattle_highlights"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle — IMPORTS → gui.impl.battle.battle_notifier (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.battle_page (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.death_cam (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.dog_tags (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.postmortem_panel (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.prebattle_highlights (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.random (Runtime module namespace reference)
- gui.impl.battle — IMPORTS → gui.impl.battle.shared (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:30Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 8 relationships.
- 2026-12-13T12:20:31Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 3 relationships.
