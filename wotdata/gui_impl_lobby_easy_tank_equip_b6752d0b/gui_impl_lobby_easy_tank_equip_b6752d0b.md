# gui.impl.lobby.easy_tank_equip runtime API

- Module: gui.impl.lobby.easy_tank_equip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:41Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cards", 
    "data_providers", 
    "easy_tank_equip_buy_price_builder", 
    "easy_tank_equip_deal_panel", 
    "easy_tank_equip_presenter", 
    "easy_tank_equip_vehicle", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

### gui.impl.lobby.easy_tank_equip.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/__init__.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/__init__.py", 
    "first_line": 5, 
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

- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.cards (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.data_providers (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip — IMPORTS → gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:41Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.
