# gui.Scaleform.daapi.view.battle.shared.minimap.entries runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.minimap.entries
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:26Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.minimap.entries

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "MinimapEntry", 
    "ReprInjector", 
    "VEHICLE_LOCATION", 
    "VehicleEntry", 
    "absolute_import", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_entryID", 
    "_isActive", 
    "_matrix", 
    "clear", 
    "getID", 
    "getMatrix", 
    "isActive", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.getMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VEHICLE_LOCATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_classTag", 
    "_guiLabel", 
    "_isAlive", 
    "_isEnemy", 
    "_isInAoI", 
    "_location", 
    "_spottedCount", 
    "_spottedTime", 
    "getActualSpottedCount", 
    "getClassTag", 
    "getGUILabel", 
    "getLocation", 
    "getSpottedAnimation", 
    "isAlive", 
    "isEnemy", 
    "isInAoI", 
    "setAlive", 
    "setGUILabel", 
    "setInAoI", 
    "setLocation", 
    "setVehicleInfo", 
    "updatePosition", 
    "wasSpotted"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getActualSpottedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getGUILabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getLocation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getSpottedAnimation

- Kind: method
- Signature: (self, pool)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isInAoI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setGUILabel

- Kind: method
- Signature: (self, guiLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setInAoI

- Kind: method
- Signature: (self, isInAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setLocation

- Kind: method
- Signature: (self, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setVehicleInfo

- Kind: method
- Signature: (self, isEnemy, guiLabel, classTag, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.updatePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.wasSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.getID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.getMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector.simple (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector.withParent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VEHICLE_LOCATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getActualSpottedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getGUILabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getLocation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.getSpottedAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isEnemy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.isInAoI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setGUILabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setInAoI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setLocation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.setVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.updatePosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry.wasSpotted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.entries — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:26Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
