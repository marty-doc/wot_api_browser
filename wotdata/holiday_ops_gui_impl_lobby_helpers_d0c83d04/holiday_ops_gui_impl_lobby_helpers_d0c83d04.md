# holiday_ops.gui.impl.lobby.helpers runtime API

- Module: holiday_ops.gui.impl.lobby.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:00Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/__init__.py", 
    "first_line": 4, 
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

- holiday_ops.gui.impl.lobby.helpers — IMPORTS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers — IMPORTS → holiday_ops.gui.impl.lobby.helpers.sounds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:00Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
