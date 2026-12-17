# last_stand.gui.scaleform.daapi.view.battle.messages.player_messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages.player_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:52Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LSPlayerMessages", 
    "absolute_import", 
    "player_messages", 
    "vehicles"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LSPlayerMessages__replaceVehicleName", 
    "_SKIP_MESSAGES", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName

- Kind: method
- Signature: (self, argName, vehId, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "argName", 
      "vehId", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._getPostfixFromEquipment

- Kind: method
- Signature: (equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._onCombatEquipmentUsed

- Kind: method
- Signature: (self, shooterID, eqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shooterID", 
      "eqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 11, 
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

- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.player_messages (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages.player_messages — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:52Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
