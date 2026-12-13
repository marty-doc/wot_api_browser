# last_stand.gui.scaleform.daapi.view.battle.messages.player_messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages.player_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:29Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 7, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._getPostfixFromEquipment

- Kind: method
- Signature: (equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages._onCombatEquipmentUsed

- Kind: method
- Signature: (self, shooterID, eqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.player_messages.LSPlayerMessages"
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

- 2026-12-13T12:33:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
