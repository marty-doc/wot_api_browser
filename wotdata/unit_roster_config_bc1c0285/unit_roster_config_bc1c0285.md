# unit_roster_config runtime API

- Module: unit_roster_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:06Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### unit_roster_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseUnitRoster", 
    "BaseUnitRosterLimits", 
    "BaseUnitRosterSlot", 
    "BattleRoyaleRoster", 
    "Comp7LightRoster", 
    "Comp7LightSlot", 
    "Comp7Roster", 
    "Comp7Slot", 
    "EpicRoster", 
    "EpicSlot", 
    "EventRoster", 
    "MapBoxRoster", 
    "RosterSlot10", 
    "RosterSlot11", 
    "RosterSlot6", 
    "RosterSlot8", 
    "SpecRoster", 
    "SquadRoster", 
    "UnitRoster", 
    "UnitRosterSlot", 
    "absolute_import"
  ]
}

### unit_roster_config.BaseUnitRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### unit_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot

- Kind: method
- Signature: (self, vehTypeCompDescr, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "unitSlotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.checkVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "unitSlotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.checkVehicleLevel

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.checkVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrList", 
      "unitSlotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.getLegionariesMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.getPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.isDefaultSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.matchVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrList", 
      "unitSlotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.matchVehicleListByLevel

- Kind: method
- Signature: (self, vehTypeCompDescrList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.matchVehicleListToSlotList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrList", 
      "unitSlotIdxList"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRoster.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRoster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### unit_roster_config.BaseUnitRosterLimits._checkVehicleClass

- Kind: method
- Signature: (self, vehicleClassIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleClassIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits._checkVehicleNation

- Kind: method
- Signature: (self, vehicleNationIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleNationIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits._checkVehicleType

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits._packLimit

- Kind: method
- Signature: (self, limitName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "limitName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits._unpackLimit

- Kind: method
- Signature: (self, limitName, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "limitName", 
      "packed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits.checkVehicleLevel

- Kind: method
- Signature: (self, vehicleClassIdx, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleClassIdx", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "limitName", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterLimits.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_LEVELS", 
    "DEFAULT_NATIONS", 
    "DEFAULT_VEHICLE_CLASSES", 
    "NATION_MASK_POWER", 
    "VEH_CLASS_MASK_POWER", 
    "_BaseUnitRosterSlot__EXACT_TYPE_PREFIX", 
    "_VEHICLE_MASKS", 
    "_VEHICLE_MASKS_SIZE", 
    "_VEHICLE_TYPE", 
    "_VEHICLE_TYPE_SIZE", 
    "checkVehicle", 
    "getPackSize", 
    "isNationMaskFull", 
    "isVehClassMaskFull", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### unit_roster_config.BaseUnitRosterSlot.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot.getPackSize

- Kind: method
- Signature: (firstByte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "firstByte"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot.isNationMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot.isVehClassMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BaseUnitRosterSlot.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_roster_config.BaseUnitRosterSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_roster_config.BattleRoyaleRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### unit_roster_config.Comp7LightRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### unit_roster_config.Comp7LightSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.Comp7Roster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### unit_roster_config.Comp7Slot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.EpicRoster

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
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### unit_roster_config.EpicSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.EventRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### unit_roster_config.MapBoxRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### unit_roster_config.RosterSlot10

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.RosterSlot11

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.RosterSlot6

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.RosterSlot8

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### unit_roster_config.SpecRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### unit_roster_config.SquadRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### unit_roster_config.UnitRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_CLOSED_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_ASSEMBLER_ARTY", 
    "MAX_UNIT_POINTS_SUM", 
    "MIN_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### unit_roster_config.UnitRosterSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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

- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits._checkVehicleClass (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits._checkVehicleNation (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits._checkVehicleType (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits._packLimit (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits._unpackLimit (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits.checkVehicleLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits.get (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits.pack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — DECLARES_METHOD → unit_roster_config.BaseUnitRosterLimits.unpack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.getPackSize (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.isNationMaskFull (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.isVehClassMaskFull (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.pack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — DECLARES_METHOD → unit_roster_config.BaseUnitRosterSlot.unpack (Runtime class dictionary)
- unit_roster_config.BaseUnitRosterSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.checkVehicle (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.checkVehicleLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.checkVehicleList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.getLegionariesMaxCount (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.getPacked (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.isDefaultSlot (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.matchVehicleList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.matchVehicleListByLevel (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.matchVehicleListToSlotList (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.pack (Runtime class dictionary)
- unit_roster_config.BaseUnitRoster — DECLARES_METHOD → unit_roster_config.BaseUnitRoster.unpack (Runtime class dictionary)
- unit_roster_config.BattleRoyaleRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.Comp7LightRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.Comp7LightSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.Comp7Roster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.Comp7Slot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.EpicRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.EpicSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.EventRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.MapBoxRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.RosterSlot10 — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.RosterSlot11 — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.RosterSlot6 — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.RosterSlot8 — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.SpecRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.SquadRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- unit_roster_config.UnitRosterSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- unit_roster_config.UnitRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:06Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 47 relationships.
