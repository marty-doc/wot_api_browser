# last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:29Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LSVehicleMessages", 
    "VehicleMessages", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleMessages__formatEntity", 
    "_VehicleMessages__handleMemoryCriticalMessage", 
    "_VehicleMessages__handleScreenShotMade", 
    "_VehicleMessages__onShowVehicleMessageByCode", 
    "_VehicleMessages__onShowVehicleMessageByKey", 
    "_addGameListeners", 
    "_dispose", 
    "_getPlayerInfo", 
    "_populate", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:29Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
