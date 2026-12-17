# UnitRoster runtime API

- Module: UnitRoster
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:07Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### UnitRoster

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseUnitRoster", 
    "BaseUnitRosterLimits", 
    "BaseUnitRosterSlot", 
    "MAX_VEHICLE_LEVEL", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_INDICES", 
    "_BAD_CLASS_INDEX", 
    "_DEFAULT_ROSTER_SLOT_PACK", 
    "_makeBitMask", 
    "_reprBitMask", 
    "_vehType__repr__", 
    "absolute_import", 
    "buildNamesDict", 
    "nations", 
    "reprBitMaskFromDict", 
    "struct", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

### UnitRoster.BaseUnitRoster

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

### UnitRoster.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot

- Kind: method
- Signature: (self, vehTypeCompDescr, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.checkVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.checkVehicleLevel

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.checkVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.getLegionariesMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.getPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.isDefaultSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.matchVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.matchVehicleListByLevel

- Kind: method
- Signature: (self, vehTypeCompDescrList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.matchVehicleListToSlotList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRoster.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRoster", 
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

### UnitRoster.BaseUnitRosterLimits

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

### UnitRoster.BaseUnitRosterLimits._checkVehicleClass

- Kind: method
- Signature: (self, vehicleClassIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits._checkVehicleNation

- Kind: method
- Signature: (self, vehicleNationIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits._checkVehicleType

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits._packLimit

- Kind: method
- Signature: (self, limitName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits._unpackLimit

- Kind: method
- Signature: (self, limitName, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits.checkVehicleLevel

- Kind: method
- Signature: (self, vehicleClassIdx, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterLimits.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterLimits", 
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

### UnitRoster.BaseUnitRosterSlot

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

### UnitRoster.BaseUnitRosterSlot.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.BaseUnitRosterSlot.getPackSize

- Kind: method
- Signature: (firstByte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.BaseUnitRosterSlot.isNationMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.BaseUnitRosterSlot.isVehClassMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.BaseUnitRosterSlot.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.BaseUnitRosterSlot.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitRoster.BaseUnitRosterSlot", 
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

### UnitRoster.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitRoster._BAD_CLASS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitRoster._DEFAULT_ROSTER_SLOT_PACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### UnitRoster._makeBitMask

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nameList", 
      "nameIndex", 
      "power"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UnitRoster._reprBitMask

- Kind: function
- Signature: (bitMask, nameList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bitMask", 
      "nameList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UnitRoster._vehType__repr__

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UnitRoster.buildNamesDict

- Kind: function
- Signature: (constDefClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "constDefClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UnitRoster.reprBitMaskFromDict

- Kind: function
- Signature: (bitMask, nameDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bitMask", 
      "nameDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitRoster.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UnitRoster.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### UnitRoster.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits._checkVehicleClass (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits._checkVehicleNation (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits._checkVehicleType (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits._packLimit (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits._unpackLimit (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits.checkVehicle (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits.checkVehicleLevel (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits.get (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits.pack (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — DECLARES_METHOD → UnitRoster.BaseUnitRosterLimits.unpack (Runtime class dictionary)
- UnitRoster.BaseUnitRosterLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.checkVehicle (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.getPackSize (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.isNationMaskFull (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.isVehClassMaskFull (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.pack (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — DECLARES_METHOD → UnitRoster.BaseUnitRosterSlot.unpack (Runtime class dictionary)
- UnitRoster.BaseUnitRosterSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster._BaseUnitRoster__checkVehicleForUnitSlot (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.checkVehicle (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.checkVehicleLevel (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.checkVehicleList (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.getLegionariesMaxCount (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.getPacked (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.isDefaultSlot (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.matchVehicleList (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.matchVehicleListByLevel (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.matchVehicleListToSlotList (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.pack (Runtime class dictionary)
- UnitRoster.BaseUnitRoster — DECLARES_METHOD → UnitRoster.BaseUnitRoster.unpack (Runtime class dictionary)
- UnitRoster.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitRoster — IMPORTS → items.vehicles (Runtime module namespace reference)
- UnitRoster — IMPORTS → nations (Runtime module namespace reference)
- UnitRoster — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:07Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 34 relationships.
