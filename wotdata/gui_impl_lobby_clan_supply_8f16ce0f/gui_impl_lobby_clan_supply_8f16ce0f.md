# gui.impl.lobby.clan_supply runtime API

- Module: gui.impl.lobby.clan_supply
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:09Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "bonus_packers", 
    "clan_supply_helpers", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "info_view", 
    "main_view", 
    "pages", 
    "sound_helper", 
    "states"
  ]
}

### gui.impl.lobby.clan_supply.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/__init__.py", 
    "first_line": 6, 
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

- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.bonus_packers (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.clan_supply_helpers (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.info_view (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.main_view (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.pages (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.sound_helper (Runtime module namespace reference)
- gui.impl.lobby.clan_supply — IMPORTS → gui.impl.lobby.clan_supply.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:09Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 7 relationships.
