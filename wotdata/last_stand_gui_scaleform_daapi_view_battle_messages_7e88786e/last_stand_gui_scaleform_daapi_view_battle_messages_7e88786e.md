# last_stand.gui.scaleform.daapi.view.battle.messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:29Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LSPlayerMessages", 
    "LSVehicleErrorMessages", 
    "LSVehicleMessages", 
    "absolute_import", 
    "player_messages", 
    "vehicle_errors", 
    "vehicle_messages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName

- Kind: method
- Signature: (self, argName, vehId, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment

- Kind: method
- Signature: (equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed

- Kind: method
- Signature: (self, shooterID, eqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_addGameListeners", 
    "_onPostMortemSwitched", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SKIP_EVENT_KEYS", 
    "_addGameListeners", 
    "_getPlayerInfo", 
    "_onPostMortemSwitched", 
    "_removeGameListeners", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:29Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.
