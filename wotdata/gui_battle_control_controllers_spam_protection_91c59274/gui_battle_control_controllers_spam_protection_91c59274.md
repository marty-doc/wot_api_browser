# gui.battle_control.controllers.spam_protection runtime API

- Module: gui.battle_control.controllers.spam_protection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:22Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spam_protection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "battle_spam_ctrl", 
    "cooldown_manager", 
    "spam_constants"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.spam_protection — IMPORTS → gui.battle_control.controllers.spam_protection.battle_spam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.spam_protection — IMPORTS → gui.battle_control.controllers.spam_protection.cooldown_manager (Runtime module namespace reference)
- gui.battle_control.controllers.spam_protection — IMPORTS → gui.battle_control.controllers.spam_protection.spam_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:12Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 3 relationships.
