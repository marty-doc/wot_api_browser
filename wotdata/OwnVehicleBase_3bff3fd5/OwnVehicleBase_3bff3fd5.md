# OwnVehicleBase runtime API

- Module: OwnVehicleBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:09Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### OwnVehicleBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "Cooldowns", 
    "DAMAGE_INFO_CODES", 
    "DAMAGE_INFO_INDICES", 
    "IS_DEVELOPMENT", 
    "ITEM_TYPES", 
    "OwnVehicleBase", 
    "RespawnState", 
    "VEHICLE_SETTING", 
    "_DO_LOG", 
    "absolute_import", 
    "namedtuple", 
    "noexcept", 
    "noneAccepted", 
    "partial", 
    "vehicles"
  ]
}

### OwnVehicleBase.Cooldowns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Cooldows(id, leftTime, baseTime)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseTime", 
    "id", 
    "leftTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### OwnVehicleBase.Cooldowns._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.Cooldowns", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.Cooldowns._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Cooldows object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.Cooldowns", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.Cooldowns._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Cooldows object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.Cooldowns", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### OwnVehicleBase.Cooldowns.baseTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

### OwnVehicleBase.Cooldowns.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

### OwnVehicleBase.Cooldowns.leftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

### OwnVehicleBase.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### OwnVehicleBase.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### OwnVehicleBase.OwnVehicleBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_OwnVehicleBase__attachToVehicle", 
    "_OwnVehicleBase__getDestroyTimes", 
    "_OwnVehicleBase__getItemsByType", 
    "_OwnVehicleBase__getTimeLeft", 
    "_OwnVehicleBase__getTimeLeftBaseTime", 
    "_OwnVehicleBase__getVehicleSetting", 
    "_OwnVehicleBase__inRespawn", 
    "_OwnVehicleBase__onDestroy", 
    "_OwnVehicleBase__set", 
    "_OwnVehicleBase__setNested", 
    "_OwnVehicleBase__setSlice", 
    "_avatar", 
    "_doLog", 
    "_entities", 
    "_serverTime", 
    "beforeRespawn", 
    "beforeSetupUpdate", 
    "currentShell", 
    "equipment", 
    "getReloadTime", 
    "getSiegeStateTimeLeft", 
    "initialUpdate", 
    "isInitialUpdated", 
    "nextShell", 
    "onBattleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "onObservedByEnemy", 
    "onSectorShooting", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "redrawVehicleOnRespawn", 
    "resetGunReloadTime", 
    "setNested_vehicleAmmoList", 
    "shells", 
    "showOwnVehicleHitDirection", 
    "stopSetupSelection", 
    "update_battleEventsSummary", 
    "update_burnoutUnavailable", 
    "update_burnoutWarning", 
    "update_destroyedDevicesIsRepairing", 
    "update_drownLevel", 
    "update_dualGunState", 
    "update_dualGunStatus", 
    "update_fixAngles", 
    "update_isOtherVehicleDamagedDevicesVisible", 
    "update_overturnLevel", 
    "update_remoteCamera", 
    "update_siegeStateStatus", 
    "update_smokeInfo", 
    "update_syncVehicleAttrs", 
    "update_targetVehicleID", 
    "update_targetingInfo", 
    "update_vehicleAmmoList", 
    "update_vehicleClipReloadTime", 
    "update_vehicleDamageInfoList", 
    "update_vehicleGunReloadTime", 
    "update_vehicleHealthInfo", 
    "update_vehicleOptionalDeviceStatusList", 
    "update_vehicleSettings", 
    "update_welcomeToSector"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__attachToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getDestroyTimes

- Kind: method
- Signature: (self, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "times"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getItemsByType

- Kind: method
- Signature: (self, ammoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "useEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "useEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__inRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "func", 
      "propname", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setNested

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "func", 
      "propname", 
      "changePath", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setSlice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "func", 
      "propname", 
      "changePath", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._doLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._entities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase._serverTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.beforeRespawn

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.beforeSetupUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.currentShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.getReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.getSiegeStateTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.initialUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.isInitialUpdated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.nextShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.onBattleEvents

- Kind: method
- Signature: (self, battleEvents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onObservedByEnemy

- Kind: method
- Signature: (self, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "detectionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onSectorShooting

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isScanning"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newVehCompactDescr", 
      "newVehOutfitCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.resetGunReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.setNested_vehicleAmmoList

- Kind: method
- Signature: (self, path, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.OwnVehicleBase.update_battleEventsSummary

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_burnoutUnavailable

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_burnoutWarning

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_destroyedDevicesIsRepairing

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_drownLevel

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_dualGunState

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_dualGunStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_fixAngles

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_overturnLevel

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_remoteCamera

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_siegeStateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_smokeInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_syncVehicleAttrs

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_targetVehicleID

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_targetingInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleAmmoList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleClipReloadTime

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleDamageInfoList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleGunReloadTime

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleHealthInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleOptionalDeviceStatusList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleSettings

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.OwnVehicleBase.update_welcomeToSector

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicleBase.OwnVehicleBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.RespawnState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RESPAWNING", 
    "VEHICLE_ALIVE", 
    "VEHICLE_DEAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### OwnVehicleBase.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### OwnVehicleBase._DO_LOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### OwnVehicleBase.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OwnVehicleBase.noexcept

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.noneAccepted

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
    "filename": "scripts/client_common/OwnVehicleBase.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OwnVehicleBase.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OwnVehicleBase.Cooldowns — DECLARES_METHOD → OwnVehicleBase.Cooldowns._asdict (Runtime class dictionary)
- OwnVehicleBase.Cooldowns — DECLARES_METHOD → OwnVehicleBase.Cooldowns._make (Runtime class dictionary)
- OwnVehicleBase.Cooldowns — DECLARES_METHOD → OwnVehicleBase.Cooldowns._replace (Runtime class dictionary)
- OwnVehicleBase.Cooldowns — DECLARES_PROPERTY → OwnVehicleBase.Cooldowns.baseTime (Runtime property descriptor)
- OwnVehicleBase.Cooldowns — DECLARES_PROPERTY → OwnVehicleBase.Cooldowns.id (Runtime property descriptor)
- OwnVehicleBase.Cooldowns — DECLARES_PROPERTY → OwnVehicleBase.Cooldowns.leftTime (Runtime property descriptor)
- OwnVehicleBase.Cooldowns — INHERITS → __builtin__.tuple (Runtime class __bases__)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__attachToVehicle (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getDestroyTimes (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getItemsByType (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeft (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getVehicleSetting (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__inRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__onDestroy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__set (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setNested (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setSlice (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._avatar (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._doLog (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._entities (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase._serverTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.beforeRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.beforeSetupUpdate (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.getReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.getSiegeStateTimeLeft (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.initialUpdate (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onBattleEvents (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onDestroy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onLeaveWorld (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onObservedByEnemy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onSectorShooting (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onSightPointerEnemySpotted (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onSightPointerInSectorChanged (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.onSightPointerVehicleDetected (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.redrawVehicleOnRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.resetGunReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.setNested_vehicleAmmoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.showOwnVehicleHitDirection (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.stopSetupSelection (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_battleEventsSummary (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_burnoutUnavailable (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_burnoutWarning (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_destroyedDevicesIsRepairing (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_drownLevel (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_dualGunState (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_dualGunStatus (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_fixAngles (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_overturnLevel (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_remoteCamera (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_siegeStateStatus (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_smokeInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_syncVehicleAttrs (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_targetVehicleID (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_targetingInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleAmmoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleClipReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleDamageInfoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleGunReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleHealthInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleOptionalDeviceStatusList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_vehicleSettings (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_METHOD → OwnVehicleBase.OwnVehicleBase.update_welcomeToSector (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicleBase.OwnVehicleBase.currentShell (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicleBase.OwnVehicleBase.equipment (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicleBase.OwnVehicleBase.isInitialUpdated (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicleBase.OwnVehicleBase.nextShell (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicleBase.OwnVehicleBase.shells (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OwnVehicleBase.RespawnState — INHERITS → __builtin__.object (Runtime class __bases__)
- OwnVehicleBase.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- OwnVehicleBase — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- OwnVehicleBase — IMPORTS → BigWorld (Runtime module namespace reference)
- OwnVehicleBase — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:09Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 75 relationships.
