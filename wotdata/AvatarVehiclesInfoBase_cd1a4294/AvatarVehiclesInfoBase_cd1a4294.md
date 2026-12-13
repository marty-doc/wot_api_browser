# AvatarVehiclesInfoBase runtime API

- Module: AvatarVehiclesInfoBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:25Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### AvatarVehiclesInfoBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AvatarVehiclesInfoBase", 
    "BigWorld", 
    "VehInfoDiffBufferEntry", 
    "absolute_import", 
    "listitems", 
    "namedtuple"
  ]
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "SET_VEH_INFO_FMT", 
    "_onVehicleUpdated", 
    "_updateVehicleInfo", 
    "avatar", 
    "setNested_vehiclesInfo", 
    "setSlice_vehiclesInfo", 
    "setVehInfo_fogOfWar", 
    "setVehInfo_frags", 
    "setVehInfo_isAlive", 
    "setVehInfo_isAvatarReady", 
    "setVehInfo_isTeamKiller", 
    "setVehInfo_position", 
    "setVehInfo_tkills"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._onVehicleUpdated

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._updateVehicleInfo

- Kind: method
- Signature: (self, vehInfo, diffBuffer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setNested_vehiclesInfo

- Kind: method
- Signature: (self, changePath, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setSlice_vehiclesInfo

- Kind: method
- Signature: (self, changePath, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_fogOfWar

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_frags

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAlive

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_position

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_tkills

- Kind: method
- Signature: (self, vehInfo, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehInfoDiffBufferEntry(new, prev)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "new", 
    "prev"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehInfoDiffBufferEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehInfoDiffBufferEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.new

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.prev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

### AvatarVehiclesInfoBase.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarVehiclesInfoBase.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._onVehicleUpdated (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._updateVehicleInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setNested_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setSlice_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_fogOfWar (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_frags (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAlive (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_position (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_METHOD → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_tkills (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — DECLARES_PROPERTY → AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.avatar (Runtime property descriptor)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — DECLARES_METHOD → AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._asdict (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — DECLARES_METHOD → AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._make (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — DECLARES_METHOD → AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._replace (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — DECLARES_PROPERTY → AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.new (Runtime property descriptor)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — DECLARES_PROPERTY → AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.prev (Runtime property descriptor)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarVehiclesInfoBase — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
