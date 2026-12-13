# holiday_ops.gui.impl.lobby.helpers runtime API

- Module: holiday_ops.gui.impl.lobby.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:03Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "ho_bonus_packer", 
    "registerHOBonusPackers", 
    "sounds"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.registerHOBonusPackers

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

- holiday_ops.gui.impl.lobby.helpers — IMPORTS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers — IMPORTS → holiday_ops.gui.impl.lobby.helpers.sounds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:03Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
