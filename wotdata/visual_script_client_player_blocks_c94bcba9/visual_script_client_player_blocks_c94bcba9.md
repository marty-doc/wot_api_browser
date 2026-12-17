# visual_script_client.player_blocks runtime API

- Module: visual_script_client.player_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:12Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### visual_script_client.player_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ASPECT", 
    "Avatar", 
    "BigWorld", 
    "Block", 
    "CTRL_MODES", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "EDITOR_TYPE", 
    "EQUIPMENT_STAGES", 
    "GetPlayerEquipmentState", 
    "GetPlayerEquipments", 
    "GetPlayerGunDispersionAngles", 
    "GetPlayerGunMarkerInfo", 
    "GetPlayerShellsState", 
    "GetPlayerVehicleDeviceState", 
    "GetPlayerVehicleGun", 
    "GetPlayerVehicleTankmanState", 
    "InitParam", 
    "IsControlModeActive", 
    "Meta", 
    "OnGunMarkerPenetrationStateChanged", 
    "OnPlayerAutoAim", 
    "OnPlayerControlModeChange", 
    "OnPlayerMoveVehicle", 
    "OnPlayerSPGMode", 
    "OnPlayerShotHit", 
    "OnPlayerShotMissed", 
    "OnPlayerSnipeMode", 
    "OnPlayerUsedAOEEquipment", 
    "OnPlayerVehicleAreaTrigger", 
    "OnPlayerVehicleContinuousBurstStart", 
    "OnPlayerVehicleContinuousBurstStop", 
    "OnPlayerVehicleDetectEnemy", 
    "OnPlayerVehicleDeviceCrit", 
    "OnPlayerVehicleDiscreteShoot", 
    "OnPlayerVehicleFireEvent", 
    "OnPlayerVehicleStun", 
    "OnPlayerVehicleTankmanEvent", 
    "OnShowTracer", 
    "OnVehicleSixthSenseActivated", 
    "PlayerControlMode", 
    "PlayerEventMeta", 
    "PlayerMeta", 
    "SLOT_TYPE", 
    "Stage", 
    "TriggerListener", 
    "TriggersManager", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "VScriptEnum", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "dependencyImporter", 
    "equipment_ctrl", 
    "errorVScript", 
    "getPartName", 
    "getPartNames", 
    "getPartState", 
    "gun_marker_ctrl", 
    "helpers", 
    "isMainGunInstallation", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

### visual_script_client.player_blocks.ASPECT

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

### visual_script_client.player_blocks.Block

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

### visual_script_client.player_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block", 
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

### visual_script_client.player_blocks.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script_client.player_blocks.EDITOR_TYPE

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

### visual_script_client.player_blocks.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### visual_script_client.player_blocks.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_canBeActivated", 
    "_equipment", 
    "_getIsReady", 
    "_getPrevStage", 
    "_getStage", 
    "_getTotalTime", 
    "_isAvailableToUse", 
    "_isEquipped"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getEquipments"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerEquipments._getEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipments", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getCurrentDispersions", 
    "_getIdealDispersion"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDirection", 
    "_getPosition", 
    "_getSize", 
    "_markerInfo"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

### visual_script_client.player_blocks.GetPlayerShellsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_curLoadPercentLeft", 
    "_shells"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerShellsState._shells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execHasDevice", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getGunDirection", 
    "_getGunPosition"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execHasTankman", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.InitParam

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

### visual_script_client.player_blocks.IsControlModeActive

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsControlModeActive__execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.IsControlModeActive.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_onGunMarkerStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged", 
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

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged

- Kind: method
- Signature: (self, _, gunMarkerState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "gunMarkerState", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerAutoAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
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

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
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

### visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnPlayerControlModeChange__CTRL_MODE_ANY", 
    "_OnPlayerControlModeChange__setOutputValues", 
    "_callOnEnter", 
    "_callOnExit", 
    "captionText", 
    "initParams", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues

- Kind: method
- Signature: (self, previousMode, currentMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "previousMode", 
      "currentMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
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

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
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

### visual_script_client.player_blocks.OnPlayerControlModeChange.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_processMoveCommand", 
    "onPlayerMove"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand

- Kind: method
- Signature: (moveCommands, commandToCheck, slotToSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "moveCommands", 
      "commandToCheck", 
      "slotToSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle", 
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

### visual_script_client.player_blocks.OnPlayerSPGMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnterTopDown", 
    "_callOnEnterTrajectory", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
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

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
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

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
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

### visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerShotHit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotHit"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerShotHit._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit", 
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

### visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit

- Kind: method
- Signature: (self, target, flags, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "target", 
      "flags", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerShotMissed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotMissed"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerShotMissed._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed", 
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

### visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSnipeMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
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

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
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

### visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onPlayerUsedAoEEquipment"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerUsedAOEEquipment", 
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

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerEnterTrigger", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger", 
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

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger

- Kind: method
- Signature: (self, trigger, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "trigger", 
      "enter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStart"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart", 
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

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStop"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop", 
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

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDetectEnemy"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy", 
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

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy

- Kind: method
- Signature: (self, new, lost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "lost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleDeviceEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit", 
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

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent

- Kind: method
- Signature: (self, deviceName, isCritical, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "deviceName", 
      "isCritical", 
      "isHit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDiscreteShoot"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot", 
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

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleFireEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent", 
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

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent

- Kind: method
- Signature: (self, isStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleStun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_reset", 
    "onStunInfoUpdated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun", 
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

### visual_script_client.player_blocks.OnPlayerVehicleStun._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stunInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleTankmanEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent", 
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

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent

- Kind: method
- Signature: (self, tankmanName, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanName", 
      "isHit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnShowTracer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onShowTracer"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnShowTracer._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer", 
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

### visual_script_client.player_blocks.OnShowTracer.onShowTracer

- Kind: method
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "attacker", 
      "isRicochet", 
      "startPoint", 
      "velocity", 
      "gravity", 
      "maxShotDist", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onSixthSenceActivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnVehicleSixthSenseActivated", 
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

### visual_script_client.player_blocks.PlayerControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerControlMode.nameToIndex

- Kind: method
- Signature: (cls, ctrlModeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctrlModeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerControlMode.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerControlMode.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerControlMode.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerEventMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.PlayerEventMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerEventMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.player_blocks.PlayerMeta._avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.PlayerMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.PlayerMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.SLOT_TYPE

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

### visual_script_client.player_blocks.Stage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.player_blocks.Stage.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Stage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/ability_common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.Stage.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Stage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/ability_common.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "destroy", 
    "onAutoAim", 
    "onPlayerContinuousBurstStart", 
    "onPlayerContinuousBurstStop", 
    "onPlayerDetectEnemy", 
    "onPlayerDetected", 
    "onPlayerDiscreteShoot", 
    "onPlayerEnterTrigger", 
    "onPlayerMove", 
    "onPlayerShotHit", 
    "onPlayerShotMissed", 
    "onPlayerUsedAoEEquipment", 
    "onPlayerVehicleDeviceEvent", 
    "onPlayerVehicleFireEvent", 
    "onPlayerVehicleTankmanEvent", 
    "onShowTracer", 
    "onSixthSenceActivated", 
    "onStunInfoUpdated", 
    "onTriggerActivated", 
    "onTriggerDeactivated", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "TriggersManager.ITriggerListener"
  ]
}

### visual_script_client.player_blocks.TriggerListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onAutoAim

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy

- Kind: method
- Signature: (self, new, lost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "lost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDetected

- Kind: method
- Signature: (self, isDetected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDetected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger

- Kind: method
- Signature: (self, trigger, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "trigger", 
      "enter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerMove

- Kind: method
- Signature: (self, moveCommands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moveCommands"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerShotHit

- Kind: method
- Signature: (self, target, flags, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "target", 
      "flags", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment

- Kind: method
- Signature: (self, name, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent

- Kind: method
- Signature: (self, deviceName, isCritical, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "deviceName", 
      "isCritical", 
      "isHit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent

- Kind: method
- Signature: (self, isStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent

- Kind: method
- Signature: (self, tankmanName, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanName", 
      "isHit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onShowTracer

- Kind: method
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "attacker", 
      "isRicochet", 
      "startPoint", 
      "velocity", 
      "gravity", 
      "maxShotDist", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stunInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TriggerListener.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TunableEventBlock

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

### visual_script_client.player_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock", 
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

### visual_script_client.player_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock", 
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

### visual_script_client.player_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock", 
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

### visual_script_client.player_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock", 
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

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.VScriptEnum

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

### visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum", 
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

### visual_script_client.player_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum", 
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

### visual_script_client.player_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum", 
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

### visual_script_client.player_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum", 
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

### visual_script_client.player_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum", 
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

### visual_script_client.player_blocks.arrayOf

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

### visual_script_client.player_blocks.buildStrKeysValue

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

### visual_script_client.player_blocks.dependencyImporter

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

### visual_script_client.player_blocks.errorVScript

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

### visual_script_client.player_blocks.getPartName

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "originalPartName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.getPartNames

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "originalPartName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.getPartState

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "originalPartName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.player_blocks.isMainGunInstallation

- Kind: function
- Signature: (gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 30, 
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

- visual_script_client.player_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.EQUIPMENT_STAGES — DECLARES_METHOD → visual_script_client.player_blocks.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_PROPERTY → visual_script_client.player_blocks.GetPlayerEquipmentState._equipment (Runtime property descriptor)
- visual_script_client.player_blocks.GetPlayerEquipmentState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipmentState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipments._getEquipments (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipments — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_PROPERTY → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo (Runtime property descriptor)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerShellsState._shells (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive — DECLARES_METHOD → visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute (Runtime class dictionary)
- visual_script_client.player_blocks.IsControlModeActive — DECLARES_METHOD → visual_script_client.player_blocks.IsControlModeActive.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.IsControlModeActive — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.captionText (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotHit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotMissed._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun._reset (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer — DECLARES_METHOD → visual_script_client.player_blocks.OnShowTracer._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer — DECLARES_METHOD → visual_script_client.player_blocks.OnShowTracer.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — DECLARES_METHOD → visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.nameToIndex (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerEventMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerEventMeta — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_PROPERTY → visual_script_client.player_blocks.PlayerMeta._avatar (Runtime property descriptor)
- visual_script_client.player_blocks.PlayerMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.Stage — DECLARES_METHOD → visual_script_client.player_blocks.Stage.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.Stage — DECLARES_METHOD → visual_script_client.player_blocks.Stage.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.Stage — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.destroy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onAutoAim (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDetected (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.subscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.unsubscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks — IMPORTS → Avatar (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → TriggersManager (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → items.vehicles (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:12Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 245 relationships.
