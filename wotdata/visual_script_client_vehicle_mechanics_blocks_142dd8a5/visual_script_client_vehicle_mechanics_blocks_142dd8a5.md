# visual_script_client.vehicle_mechanics_blocks runtime API

- Module: visual_script_client.vehicle_mechanics_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:15Z
- Symbols: 316
- Resources: 0

## Runtime symbols

### visual_script_client.vehicle_mechanics_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ASPECT", 
    "AUTORELOADER_SURGE_RESTRICTION", 
    "AcceleratorStatusEnum", 
    "AutoreloaderSurgeStateEnum", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "Block", 
    "BustleFeedStateEnum", 
    "ConcentrationModeStateEnum", 
    "GetTemperatureTimeLeft", 
    "HeatingZonesGunEnum", 
    "IMechanicCommandsListenerLogic", 
    "IWheeledDashListenerLogic", 
    "LowChargeShotStateEnum", 
    "OVERHEAT_GAIN_STATE", 
    "OnAccuracyStacksState", 
    "OnAutoreloaderSurgeState", 
    "OnAuxiliaryRocketLauncherState", 
    "OnBattleFuryState", 
    "OnBustleFeedState", 
    "OnChargeShotParams", 
    "OnChargeShotState", 
    "OnCombatThrottleState", 
    "OnConcentrationModeState", 
    "OnHeatingZonesGunState", 
    "OnLowChargeShotState", 
    "OnOverheatGunParams", 
    "OnOverheatGunState", 
    "OnOverheatStacksState", 
    "OnPillboxSiegeModeState", 
    "OnPowerModeState", 
    "OnPropellantGunState", 
    "OnRechargeableNitroState", 
    "OnShellCalibrationState", 
    "OnShellParamsSwitcherGunState", 
    "OnSightPointerState", 
    "OnStagedJetBoostersState", 
    "OnStanceDanceState", 
    "OnStationaryReloadState", 
    "OnSupportWeaponState", 
    "OnTargetDesignatorState", 
    "OnTemperatureGunState", 
    "OnVehicleMechanicCommand", 
    "OnWheeledDashImpulse", 
    "OnWheeledDashState", 
    "OverheatGainStateEnum", 
    "OverheatGunEnum", 
    "PhasedMechanicStateEnum", 
    "PowerModeStateEnum", 
    "PropellantGunEnum", 
    "RechargeableNitroStateEnum", 
    "SIGHT_POINTER_COMMON_CONSTANTS", 
    "SLOT_TYPE", 
    "SecondaryGunStateEnum", 
    "ServerTime", 
    "ShellParamsSwitcherGunEnum", 
    "SightPointerStateEnum", 
    "StationaryReloadEnum", 
    "StationaryReloadLockEnum", 
    "TARGET_DESIGNATOR_STATE", 
    "TargetDesignatorStateEnum", 
    "TemperatureGunEnum", 
    "VEHICLE_MECHANIC_USED_COMMANDS", 
    "VehicleMechanicEventsBlock", 
    "VehicleMechanicKeys", 
    "VehicleMechanicLifeCycleEventsBlock", 
    "VehicleMechanicStateEventsBlock", 
    "VehicleMechanicsMeta", 
    "VehicleSelectableMechanicEventsBlock", 
    "VehicleSiegeStateEnum", 
    "WheeledDashDirectionEnum", 
    "_AUTORELOADER_SURGE_RESTRICTION_TO_ERROR_KEY", 
    "_logger", 
    "absolute_import", 
    "cgf_helpers", 
    "dependencyImporter", 
    "eventHandler", 
    "logging", 
    "typing"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.ASPECT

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

### visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALREADY_ACTIVE", 
    "CLIP_FULL", 
    "NO_AMMO", 
    "NO_CHARGES", 
    "NO_RESTRICTION", 
    "SHORT_RELOAD_TIME", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTopPriorityRestriction"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction

- Kind: method
- Signature: (cls, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "restrictions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum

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

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Kind: method
- Signature: (isLocked=False, isDisabled=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isLocked", 
      "isDisabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.Block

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

### visual_script_client.vehicle_mechanics_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block", 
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

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft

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
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum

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

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic.onMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onImpulseStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic.onImpulseStarted

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/mechanic_interfaces.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CHARGE_MAX", 
    "CHARGE_MIN", 
    "DT_GAIN", 
    "DT_LOOSE", 
    "DT_PROGRESS_FULL", 
    "DT_PROGRESS_ZERO", 
    "NO_SHELL_IN_CHAMBER", 
    "NULL_STATE", 
    "STACK_GAIN", 
    "STACK_LOOSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnAutoreloaderSurgeState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._OnAutoreloaderSurgeState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnAuxiliaryRocketLauncherState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._OnAuxiliaryRocketLauncherState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnBattleFuryState__recacheState", 
    "_OnBattleFuryState__setSlots", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__recacheState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__setSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnBustleFeedState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._OnBustleFeedState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onComponentParamsCollected"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnChargeShotState__updateStateParams", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._OnChargeShotState__updateStateParams

- Kind: method
- Signature: (self, currentState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnLowChargeShotState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._OnLowChargeShotState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onComponentParamsCollected"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onStateObservation"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnRechargeableNitroState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._OnRechargeableNitroState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnShellParamsSwitcherGunState__setState", 
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._OnShellParamsSwitcherGunState__setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnSightPointerState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._OnSightPointerState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnStagedJetBoostersState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._OnStagedJetBoostersState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnStanceDanceState__updateCurrentState", 
    "_OnStanceDanceState__updatePrevState", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updateCurrentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updatePrevState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnTargetDesignatorState__updateState", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._OnTargetDesignatorState__updateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_getInitParamMechanics", 
    "onMechanicCommand", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand._getInitParamMechanics

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "onImpulseStarted", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse._getVehicleMechanicKey

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onImpulseStarted

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnWheeledDashState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._OnWheeledDashState__forwardStateToVSE

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._getVehicleMechanicKey

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 1214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum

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

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum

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

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SIGHT_POINTER_COMMON_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANIMATION_DELAY", 
    "MIN_ACTIVE_DURATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.SLOT_TYPE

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

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ServerTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_execValue", 
    "blockAspects", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.ServerTime._execValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_blocks.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum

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

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum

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

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum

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

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TARGET_DESIGNATOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "PRE_BATTLE", 
    "READY"
  ], 
  "bases": []
}

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum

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

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_VehicleMechanicEventsBlock__subscribe", 
    "_VehicleMechanicEventsBlock__unsubscribe", 
    "_getVehicleMechanicKey", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onComponentAvatarReady", 
    "_onComponentDestroyed", 
    "_onComponentParamsCollected", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockCategory"
  ], 
  "bases": [
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInitParamMechanics", 
    "_getVehicleMechanicKey", 
    "initParams"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
  ]
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getInitParamMechanics

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey

- Kind: method
- Signature: (cls, initParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_mechanics_common.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum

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

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum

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

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_mechanics_blocks.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.vehicle_mechanics_blocks._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### visual_script_client.vehicle_mechanics_blocks.dependencyImporter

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

### visual_script_client.vehicle_mechanics_blocks.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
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

- visual_script_client.vehicle_mechanics_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft._execute (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft — INHERITS → visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic.onImpulseStarted (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._OnAutoreloaderSurgeState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._OnAuxiliaryRocketLauncherState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__recacheState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__setSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._OnBustleFeedState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._OnChargeShotState__updateStateParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._OnLowChargeShotState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._OnRechargeableNitroState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._OnShellParamsSwitcherGunState__setState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._OnSightPointerState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._OnStagedJetBoostersState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updateCurrentState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updatePrevState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._OnTargetDesignatorState__updateState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicCommand (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onImpulseStarted (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — INHERITS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._OnWheeledDashState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SIGHT_POINTER_COMMON_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ServerTime — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ServerTime._execValue (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ServerTime.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ServerTime.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ServerTime.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock — INHERITS → visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock.initParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock — INHERITS → visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.vehicle_mechanics_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks — IMPORTS → cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks — IMPORTS → logging (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:15Z | runtime_introspection | Read-only REPL inventory: 316 symbols and 324 relationships.
