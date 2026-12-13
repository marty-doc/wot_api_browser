# last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:29Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LSVehicleErrorMessages", 
    "VehicleErrorMessages", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleErrorMessages__onCrosshairLayoutChanged", 
    "_VehicleErrorMessages__onShowVehicleErrorByKey", 
    "_addGameListeners", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.LSVehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors.VehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:29Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
