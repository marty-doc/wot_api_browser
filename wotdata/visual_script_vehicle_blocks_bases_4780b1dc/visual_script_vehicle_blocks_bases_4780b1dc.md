# visual_script.vehicle_blocks_bases runtime API

- Module: visual_script.vehicle_blocks_bases
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:06Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### visual_script.vehicle_blocks_bases

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Block", 
    "GetTankOptDevicesHPModBase", 
    "GunTypeInfoBase", 
    "IsInHangarBase", 
    "NoCrewCriticalBase", 
    "NoDeviceCriticalBase", 
    "NoInnerDeviceDamagedBase", 
    "OptionalDevicesBase", 
    "SLOT_TYPE", 
    "VehicleClassBase", 
    "VehicleClipFullAndReadyBase", 
    "VehicleCooldownEquipmentBase", 
    "VehicleForwardSpeedBase", 
    "VehicleMeta", 
    "VehicleRadioDistanceBase", 
    "absolute_import", 
    "arrayOf"
  ]
}

### visual_script.vehicle_blocks_bases.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.vehicle_blocks_bases.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "editorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.GunTypeInfoBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.GunTypeInfoBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.GunTypeInfoBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.IsInHangarBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.vehicle_blocks_bases.IsInHangarBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.IsInHangarBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.NoCrewCriticalBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.NoCrewCriticalBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.NoCrewCriticalBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.NoDeviceCriticalBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.NoDeviceCriticalBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.NoDeviceCriticalBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.OptionalDevicesBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.OptionalDevicesBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.OptionalDevicesBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleClassBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleClassBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleClassBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks_bases.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_blocks_bases.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/slot_types.py", 
    "first_line": 50, 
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

- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._getInitParams (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._getSlots (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block._writeLog (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.blockId (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.onFinishScript (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.onStartScript (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.planName (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.validate (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — DECLARES_METHOD → visual_script.vehicle_blocks_bases.Block.validateAllRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.GunTypeInfoBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.IsInHangarBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.IsInHangarBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.IsInHangarBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.NoCrewCriticalBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.NoDeviceCriticalBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.OptionalDevicesBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClassBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleClassBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleClassBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClassBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase — DECLARES_METHOD → visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase — INHERITS → visual_script.block.Block (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:06Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 54 relationships.
