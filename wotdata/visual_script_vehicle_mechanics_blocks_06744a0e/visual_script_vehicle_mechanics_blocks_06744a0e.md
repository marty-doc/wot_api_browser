# visual_script.vehicle_mechanics_blocks runtime API

- Module: visual_script.vehicle_mechanics_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:06Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### visual_script.vehicle_mechanics_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ASPECT", 
    "AUTORELOADER_SURGE_STATE", 
    "AcceleratorStatus", 
    "AcceleratorStatusEnum", 
    "AutoreloaderSurgeStateEnum", 
    "BUSTLE_FEED_STATE", 
    "BustleFeedStateEnum", 
    "CONCENTRATION_MODE_STATE", 
    "ConcentrationModeStateEnum", 
    "GUN_LOCK_REASONS", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunEnum", 
    "LowChargeShotReloadingState", 
    "LowChargeShotStateEnum", 
    "OVERHEAT_GAIN_STATE", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGainStateEnum", 
    "OverheatGunEnum", 
    "PHASED_MECHANIC_STATE", 
    "POWER_MODE_STATE", 
    "PROPELLANT_GUN_STATE", 
    "PhasedMechanicStateEnum", 
    "PowerModeStateEnum", 
    "PropellantGunEnum", 
    "RECHARGEABLE_NITRO_STATE", 
    "RechargeableNitroStateEnum", 
    "SECONDARY_GUN_STATE", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "SIGHT_POINTER_STATE", 
    "STATIONARY_RELOAD_STATE", 
    "SecondaryGunStateEnum", 
    "ShellParamsSwitcherGunEnum", 
    "SightPointerStateEnum", 
    "StationaryReloadEnum", 
    "StationaryReloadLockEnum", 
    "TARGET_DESIGNATOR_STATE", 
    "TEMPERATURE_GUN_STATE", 
    "TargetDesignatorStateEnum", 
    "TemperatureGunEnum", 
    "VEHICLE_SIEGE_STATE", 
    "VScriptEnum", 
    "VehicleMechanicsMeta", 
    "VehicleMeta", 
    "VehicleSiegeStateEnum", 
    "WheeledDashDirection", 
    "WheeledDashDirectionEnum", 
    "absolute_import", 
    "typing"
  ]
}

### visual_script.vehicle_mechanics_blocks.ASPECT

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

### visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script.vehicle_mechanics_blocks.AcceleratorStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BOTH", 
    "LEFT", 
    "NONE", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum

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

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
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

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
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

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum", 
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

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum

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

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum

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

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DEPLOYING", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum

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

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.GUN_LOCK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEATH_ZONE", 
    "NONE", 
    "OVERTURN", 
    "TELEPORTING", 
    "TURRET_ROTATOR_DESTROYED", 
    "UNDER_PRESSURE", 
    "UNDER_WATER"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum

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

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum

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

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE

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

### visual_script.vehicle_mechanics_blocks.OVERHEAT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum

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

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum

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

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.POWER_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_MODES", 
    "MAX_MODE", 
    "NOT_ACTIVE", 
    "PREPARING", 
    "STATIC_MODES"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHARGING", 
    "DISCHARGING", 
    "IDLE", 
    "PAUSE", 
    "STATIC_STATES", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum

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

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum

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

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum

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

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum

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

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE_STATES_ALL", 
    "CHARGED", 
    "NOT_CHARGED", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "SWITCHING_STATES", 
    "_IDX_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum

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

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum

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

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum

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

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum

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

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum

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

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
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

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum", 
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

### visual_script.vehicle_mechanics_blocks.TARGET_DESIGNATOR_STATE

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

### visual_script.vehicle_mechanics_blocks.TEMPERATURE_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLING_DELAY", 
    "COOLING_STATES", 
    "STATIC_STATES"
  ], 
  "bases": [
    "constants.TEMPERATURE_MECHANIC_STATE"
  ]
}

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum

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

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum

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

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum", 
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

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.vehicle_mechanics_blocks.VScriptEnum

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

### visual_script.vehicle_mechanics_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum", 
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

### visual_script.vehicle_mechanics_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum", 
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

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum", 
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

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum", 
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

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum", 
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

### visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta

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

### visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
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

### visual_script.vehicle_mechanics_blocks.VehicleMeta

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

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta", 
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

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta", 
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

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta", 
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

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum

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

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum", 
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

### visual_script.vehicle_mechanics_blocks.WheeledDashDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKWARD", 
    "FORWARD", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum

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

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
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

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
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

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.vehicle_mechanics_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OVERHEAT_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PropellantGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.TEMPERATURE_GUN_STATE — INHERITS → constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum — DECLARES_METHOD → visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirection — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:06Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 119 relationships.
