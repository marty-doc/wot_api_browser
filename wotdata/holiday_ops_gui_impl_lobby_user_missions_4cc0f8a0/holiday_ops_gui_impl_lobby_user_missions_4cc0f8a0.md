# holiday_ops.gui.impl.lobby.user_missions runtime API

- Module: holiday_ops.gui.impl.lobby.user_missions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:51Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.user_missions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "absolute_import", 
    "presenters", 
    "registerHolidayBanner", 
    "registerUmgPresenters"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.registerHolidayBanner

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.registerUmgPresenters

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/__init__.py", 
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

- holiday_ops.gui.impl.lobby.user_missions — IMPORTS → holiday_ops.gui.impl.lobby.user_missions.presenters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:51Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
