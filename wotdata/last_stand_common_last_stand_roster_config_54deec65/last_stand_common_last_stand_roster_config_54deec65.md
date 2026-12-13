# last_stand_common.last_stand_roster_config runtime API

- Module: last_stand_common.last_stand_roster_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:46Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### last_stand_common.last_stand_roster_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseUnitRoster", 
    "BaseUnitRosterLimits", 
    "LastStandRoster", 
    "RosterSlot10", 
    "absolute_import"
  ]
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_CLOSED_SLOTS", 
    "MAX_EMPTY_SLOTS", 
    "MAX_LEGIONARIES_COUNT", 
    "MAX_SLOTS", 
    "MAX_UNIT_ASSEMBLER_ARTY", 
    "MAX_UNIT_POINTS_SUM", 
    "MAX_VEHICLES", 
    "MIN_UNIT_POINTS_SUM", 
    "MIN_VEHICLES", 
    "SLOT_TYPE", 
    "_BaseUnitRoster__checkVehicleForUnitSlot", 
    "checkVehicle", 
    "checkVehicleLevel", 
    "checkVehicleList", 
    "getLegionariesMaxCount", 
    "getPacked", 
    "isDefaultSlot", 
    "matchVehicleList", 
    "matchVehicleListByLevel", 
    "matchVehicleListToSlotList", 
    "pack", 
    "unpack"
  ], 
  "bases": []
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot

- Kind: method
- Signature: (self, vehTypeCompDescr, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicleLevel

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.getLegionariesMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.getPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.isDefaultSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleListByLevel

- Kind: method
- Signature: (self, vehTypeCompDescrList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleListToSlotList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRoster.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRoster"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_LIMITS_PACK_FORMAT", 
    "_ROSTER_LIMIT_INDICES", 
    "_ROSTER_LIMIT_NAMES", 
    "_checkVehicleClass", 
    "_checkVehicleNation", 
    "_checkVehicleType", 
    "_packLimit", 
    "_unpackLimit", 
    "checkVehicle", 
    "checkVehicleLevel", 
    "get", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleClass

- Kind: method
- Signature: (self, vehicleClassIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleNation

- Kind: method
- Signature: (self, vehicleNationIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleType

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._packLimit

- Kind: method
- Signature: (self, limitName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._unpackLimit

- Kind: method
- Signature: (self, limitName, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.checkVehicleLevel

- Kind: method
- Signature: (self, vehicleClassIdx, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_roster_config.BaseUnitRosterLimits"
}

### last_stand_common.last_stand_roster_config.LastStandRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### last_stand_common.last_stand_roster_config.RosterSlot10

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleClass (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleNation (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._checkVehicleType (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._packLimit (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits._unpackLimit (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.checkVehicle (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.checkVehicleLevel (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.get (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.pack (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRosterLimits.unpack (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRosterLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicle (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicleLevel (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.checkVehicleList (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.getLegionariesMaxCount (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.getPacked (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.isDefaultSlot (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleList (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleListByLevel (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.matchVehicleListToSlotList (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.pack (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.BaseUnitRoster — DECLARES_METHOD → last_stand_common.last_stand_roster_config.BaseUnitRoster.unpack (Runtime class dictionary)
- last_stand_common.last_stand_roster_config.LastStandRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- last_stand_common.last_stand_roster_config.RosterSlot10 — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:46Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
