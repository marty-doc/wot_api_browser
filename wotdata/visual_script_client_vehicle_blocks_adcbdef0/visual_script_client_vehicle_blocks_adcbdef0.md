# visual_script_client.vehicle_blocks runtime API

- Module: visual_script_client.vehicle_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:14Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### visual_script_client.vehicle_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "DROWN_WARNING_LEVEL", 
    "DrownWarningLevelEnum", 
    "EDITOR_TYPE", 
    "EntitySync", 
    "GameObjectToVehicle", 
    "GetAnyVehicle", 
    "GetNearestAliveVehicle", 
    "GetTankOptDevicesHPMod", 
    "GetTankOptDevicesHPModBase", 
    "GetVehicleDrownLevel", 
    "GetVehicleLabel", 
    "GetVehicleOverturnLevel", 
    "GetVehicleTier", 
    "GunTypeInfo", 
    "GunTypeInfoBase", 
    "IItemsCache", 
    "IS_VS_EDITOR", 
    "InitParam", 
    "IsInHangar", 
    "IsInHangarBase", 
    "IsVehicleBurning", 
    "LOG_DEBUG_DEV", 
    "NoCrewCritical", 
    "NoCrewCriticalBase", 
    "NoInnerDeviceDamaged", 
    "NoInnerDeviceDamagedBase", 
    "OVERTURN_WARNING_LEVEL", 
    "OnAnyVehicleDamaged", 
    "OnAnyVehicleDestroyed", 
    "OnAnyVehicleRespawned", 
    "OnDiscreteShotDone", 
    "OnVehicleCollided", 
    "OnVehicleHit", 
    "OnVehicleShot", 
    "OptionalDevices", 
    "OptionalDevicesBase", 
    "OverturnWarningLevelEnum", 
    "OwnVehicle", 
    "SLOT_TYPE", 
    "TunableEventBlock", 
    "VEHICLE_CLASSES", 
    "VScriptEnum", 
    "VehicleClass", 
    "VehicleClassBase", 
    "VehicleClipFullAndReady", 
    "VehicleClipFullAndReadyBase", 
    "VehicleCooldownEquipment", 
    "VehicleCooldownEquipmentBase", 
    "VehicleForwardSpeed", 
    "VehicleForwardSpeedBase", 
    "VehicleMaxSpeed", 
    "VehicleMeta", 
    "VehicleRadioDistance", 
    "VehicleRadioDistanceBase", 
    "VehicleRespawnComponent", 
    "absolute_import", 
    "buildStrKeysValue", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "random", 
    "typing", 
    "weakref"
  ]
}

### visual_script_client.vehicle_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_blocks.Block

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

### visual_script_client.vehicle_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.Block", 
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

### visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isDrowning"
  ], 
  "bases": []
}

### visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL.isDrowning

- Kind: method
- Signature: (cls, warningLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "warningLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_blocks.GameObjectToVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GameObjectToVehicle._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GameObjectToVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GameObjectToVehicle.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GameObjectToVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetAnyVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetAnyVehicle__checkVehicle", 
    "_execute", 
    "_settingTypes", 
    "blockAspects", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GetAnyVehicle._GetAnyVehicle__checkVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetAnyVehicle._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetAnyVehicle.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetAnyVehicle.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetNearestAliveVehicle__checkVehicle", 
    "_execute", 
    "_settingTypes", 
    "blockAspects", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle._GetNearestAliveVehicle__checkVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase"
  ]
}

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase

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

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase", 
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

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getData", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleDrownLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleDrownLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLabel", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GetVehicleLabel._getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleLabel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleLabel.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleLabel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getData", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleOverturnLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleOverturnLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.vehicle_blocks.GetVehicleTier._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleTier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GetVehicleTier.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleTier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GunTypeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.GunTypeInfoBase"
  ]
}

### visual_script_client.vehicle_blocks.GunTypeInfo._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GunTypeInfo.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.GunTypeInfoBase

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

### visual_script_client.vehicle_blocks.GunTypeInfoBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfoBase", 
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

### visual_script_client.vehicle_blocks.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### visual_script_client.vehicle_blocks.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

### visual_script_client.vehicle_blocks.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

### visual_script_client.vehicle_blocks.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

### visual_script_client.vehicle_blocks.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.vehicle_blocks.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_blocks.IsInHangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.IsInHangarBase"
  ]
}

### visual_script_client.vehicle_blocks.IsInHangar._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IsInHangar.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IsInHangarBase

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

### visual_script_client.vehicle_blocks.IsInHangarBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangarBase", 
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

### visual_script_client.vehicle_blocks.IsVehicleBurning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.IsVehicleBurning._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IsVehicleBurning", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.IsVehicleBurning.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.IsVehicleBurning", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.NoCrewCritical

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.NoCrewCriticalBase"
  ]
}

### visual_script_client.vehicle_blocks.NoCrewCritical._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCritical", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.NoCrewCritical.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCritical", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.NoCrewCriticalBase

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

### visual_script_client.vehicle_blocks.NoCrewCriticalBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCriticalBase", 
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

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase"
  ]
}

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase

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

### visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase", 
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

### visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BLOCKED", 
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isOverturned"
  ], 
  "bases": []
}

### visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL.isOverturned

- Kind: method
- Signature: (cls, warningLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "warningLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnAnyVehicleDamaged__onDamageReceived", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged._OnAnyVehicleDamaged__onDamageReceived

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnAnyVehicleDestroyed__onVehicleKilled", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed._OnAnyVehicleDestroyed__onVehicleKilled

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_vehicleRespawnHandler", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned._vehicleRespawnHandler

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnDiscreteShotDone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnDiscreteShotDone__onDiscreteShotDone", 
    "_OnDiscreteShotDone__subscribe", 
    "_OnDiscreteShotDone__unsubscribe", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__onDiscreteShotDone

- Kind: method
- Signature: (self, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnDiscreteShotDone.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleCollided

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onVehicleCollided", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnVehicleCollided._onVehicleCollided

- Kind: method
- Signature: (self, vehicleId, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "velocity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleCollided.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleCollided.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleCollided.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleHit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnVehicleHit__onVehicleHit", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnVehicleHit._OnVehicleHit__onVehicleHit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.OnVehicleHit.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleHit.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleHit.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnVehicleShot__onVehicleShot", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.OnVehicleShot._OnVehicleShot__onVehicleShot

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.vehicle_blocks.OnVehicleShot.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleShot.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OnVehicleShot.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OptionalDevices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.OptionalDevicesBase"
  ]
}

### visual_script_client.vehicle_blocks.OptionalDevices._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OptionalDevices.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OptionalDevicesBase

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

### visual_script_client.vehicle_blocks.OptionalDevicesBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevicesBase", 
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

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.SLOT_TYPE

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

### visual_script_client.vehicle_blocks.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.vehicle_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleClassBase"
  ]
}

### visual_script_client.vehicle_blocks.VehicleClass._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClass", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleClass.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClass", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleClassBase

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

### visual_script_client.vehicle_blocks.VehicleClassBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClassBase", 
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

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase"
  ]
}

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReady", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReady", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase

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

### visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase", 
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

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase"
  ]
}

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase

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

### visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase", 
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

### visual_script_client.vehicle_blocks.VehicleForwardSpeed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase"
  ]
}

### visual_script_client.vehicle_blocks.VehicleForwardSpeed._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleForwardSpeed.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleForwardSpeedBase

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

### visual_script_client.vehicle_blocks.VehicleForwardSpeedBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeedBase", 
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

### visual_script_client.vehicle_blocks.VehicleMaxSpeed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_blocks.VehicleMaxSpeed._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMaxSpeed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleMaxSpeed.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMaxSpeed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleMeta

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

### visual_script_client.vehicle_blocks.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta", 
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

### visual_script_client.vehicle_blocks.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta", 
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

### visual_script_client.vehicle_blocks.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta", 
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

### visual_script_client.vehicle_blocks.VehicleRadioDistance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase"
  ]
}

### visual_script_client.vehicle_blocks.VehicleRadioDistance._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRadioDistance.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_blocks.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRadioDistanceBase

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

### visual_script_client.vehicle_blocks.VehicleRadioDistanceBase._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistanceBase", 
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

### visual_script_client.vehicle_blocks.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "owner", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/misc.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_blocks.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- visual_script_client.vehicle_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL — DECLARES_METHOD → visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL.isDrowning (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.DrownWarningLevelEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GameObjectToVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GameObjectToVehicle._exec (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GameObjectToVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GameObjectToVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GameObjectToVehicle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GameObjectToVehicle — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetAnyVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetAnyVehicle._GetAnyVehicle__checkVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetAnyVehicle._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetAnyVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetAnyVehicle.initParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetAnyVehicle — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetNearestAliveVehicle._GetNearestAliveVehicle__checkVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetNearestAliveVehicle._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetNearestAliveVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetNearestAliveVehicle.initParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod — INHERITS → visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleDrownLevel._getData (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleDrownLevel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleLabel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleLabel._getLabel (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleLabel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleLabel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleLabel — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleLabel — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleOverturnLevel._getData (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleOverturnLevel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleTier — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleTier._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleTier — DECLARES_METHOD → visual_script_client.vehicle_blocks.GetVehicleTier.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleTier — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfoBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.GunTypeInfoBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfoBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfoBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfo — DECLARES_METHOD → visual_script_client.vehicle_blocks.GunTypeInfo._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfo — DECLARES_METHOD → visual_script_client.vehicle_blocks.GunTypeInfo.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfo — INHERITS → visual_script.vehicle_blocks_bases.GunTypeInfoBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_METHOD → visual_script_client.vehicle_blocks.IItemsCache.fini (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_METHOD → visual_script_client.vehicle_blocks.IItemsCache.init (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_METHOD → visual_script_client.vehicle_blocks.IItemsCache.onDisconnected (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_METHOD → visual_script_client.vehicle_blocks.IItemsCache.update (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_PROPERTY → visual_script_client.vehicle_blocks.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_PROPERTY → visual_script_client.vehicle_blocks.IItemsCache.items (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache — DECLARES_PROPERTY → visual_script_client.vehicle_blocks.IItemsCache.waitForSync (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- visual_script_client.vehicle_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsInHangarBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.IsInHangarBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangarBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsInHangar — DECLARES_METHOD → visual_script_client.vehicle_blocks.IsInHangar._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangar — DECLARES_METHOD → visual_script_client.vehicle_blocks.IsInHangar.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangar — INHERITS → visual_script.vehicle_blocks_bases.IsInHangarBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsVehicleBurning — DECLARES_METHOD → visual_script_client.vehicle_blocks.IsVehicleBurning._exec (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsVehicleBurning — DECLARES_METHOD → visual_script_client.vehicle_blocks.IsVehicleBurning.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsVehicleBurning — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsVehicleBurning — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoCrewCriticalBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCritical — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoCrewCritical._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoCrewCritical — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoCrewCritical.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoCrewCritical — INHERITS → visual_script.vehicle_blocks_bases.NoCrewCriticalBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoInnerDeviceDamaged._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.NoInnerDeviceDamaged.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged — INHERITS → visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL — DECLARES_METHOD → visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL.isOverturned (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDamaged._OnAnyVehicleDamaged__onDamageReceived (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed._OnAnyVehicleDestroyed__onVehicleKilled (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleRespawned._vehicleRespawnHandler (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__onDiscreteShotDone (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnDiscreteShotDone.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleCollided — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleCollided._onVehicleCollided (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleCollided.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleCollided.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleCollided.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleCollided — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleHit — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleHit._OnVehicleHit__onVehicleHit (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleHit.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleHit.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleHit.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleHit — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleShot — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleShot._OnVehicleShot__onVehicleShot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleShot.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleShot.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot — DECLARES_METHOD → visual_script_client.vehicle_blocks.OnVehicleShot.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleShot — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevicesBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.OptionalDevicesBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevicesBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevicesBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevices — DECLARES_METHOD → visual_script_client.vehicle_blocks.OptionalDevices._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevices — DECLARES_METHOD → visual_script_client.vehicle_blocks.OptionalDevices.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevices — INHERITS → visual_script.vehicle_blocks_bases.OptionalDevicesBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.vehicle_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClassBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClassBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClassBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClassBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClass — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClass._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClass — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClass.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClass — INHERITS → visual_script.vehicle_blocks_bases.VehicleClassBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClipFullAndReady._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleClipFullAndReady.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady — INHERITS → visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleCooldownEquipment._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleCooldownEquipment.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment — INHERITS → visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleForwardSpeedBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleForwardSpeed._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleForwardSpeed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed — INHERITS → visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleMaxSpeed._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleMaxSpeed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRadioDistanceBase — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRadioDistanceBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRadioDistanceBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRadioDistance — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRadioDistance._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRadioDistance — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRadioDistance.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRadioDistance — INHERITS → visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — DECLARES_METHOD → visual_script_client.vehicle_blocks.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- visual_script_client.vehicle_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → EntitySync (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → OwnVehicle (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → random (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script_client.vehicle_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:14Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 216 relationships.
