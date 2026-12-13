# OwnVehicle runtime API

- Module: OwnVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:10Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### OwnVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "OwnVehicle", 
    "OwnVehicleBase", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### OwnVehicle.OwnVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "_doLog", 
    "_entities", 
    "_serverTime", 
    "initialUpdate"
  ], 
  "bases": [
    "OwnVehicleBase.OwnVehicleBase"
  ]
}

### OwnVehicle.OwnVehicle._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicle"
}

### OwnVehicle.OwnVehicle._doLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicle"
}

### OwnVehicle.OwnVehicle._entities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicle"
}

### OwnVehicle.OwnVehicle._serverTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicle"
}

### OwnVehicle.OwnVehicle.initialUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicle"
}

### OwnVehicle.OwnVehicleBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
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

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__attachToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getDestroyTimes

- Kind: method
- Signature: (self, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getItemsByType

- Kind: method
- Signature: (self, ammoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__inRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__setNested

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__setSlice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._doLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._entities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase._serverTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.beforeRespawn

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.beforeSetupUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.currentShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.getReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.getSiegeStateTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.initialUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.isInitialUpdated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.nextShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onBattleEvents

- Kind: method
- Signature: (self, battleEvents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onObservedByEnemy

- Kind: method
- Signature: (self, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onSectorShooting

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.resetGunReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.setNested_vehicleAmmoList

- Kind: method
- Signature: (self, path, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_battleEventsSummary

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_burnoutUnavailable

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_burnoutWarning

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_destroyedDevicesIsRepairing

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_drownLevel

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_dualGunState

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_dualGunStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_fixAngles

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_overturnLevel

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_remoteCamera

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_siegeStateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_smokeInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_syncVehicleAttrs

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_targetVehicleID

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_targetingInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleAmmoList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleClipReloadTime

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleDamageInfoList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleGunReloadTime

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleHealthInfo

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleOptionalDeviceStatusList

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleSettings

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_welcomeToSector

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__attachToVehicle (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__getDestroyTimes (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__getItemsByType (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeft (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__getVehicleSetting (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__inRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__onDestroy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__set (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__setNested (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._OwnVehicleBase__setSlice (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._avatar (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._doLog (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._entities (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase._serverTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.beforeRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.beforeSetupUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.getReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.getSiegeStateTimeLeft (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.initialUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onBattleEvents (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onDestroy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onLeaveWorld (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onObservedByEnemy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onSectorShooting (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onSightPointerEnemySpotted (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onSightPointerInSectorChanged (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.onSightPointerVehicleDetected (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.redrawVehicleOnRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.resetGunReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.setNested_vehicleAmmoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.showOwnVehicleHitDirection (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.stopSetupSelection (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_battleEventsSummary (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_burnoutUnavailable (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_burnoutWarning (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_destroyedDevicesIsRepairing (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_drownLevel (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_dualGunState (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_dualGunStatus (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_fixAngles (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_overturnLevel (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_remoteCamera (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_siegeStateStatus (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_smokeInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_syncVehicleAttrs (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_targetVehicleID (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_targetingInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleAmmoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleClipReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleDamageInfoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleGunReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleHealthInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleOptionalDeviceStatusList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_vehicleSettings (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_METHOD → OwnVehicle.OwnVehicleBase.update_welcomeToSector (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicle.OwnVehicleBase.currentShell (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicle.OwnVehicleBase.equipment (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicle.OwnVehicleBase.isInitialUpdated (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicle.OwnVehicleBase.nextShell (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase — DECLARES_PROPERTY → OwnVehicle.OwnVehicleBase.shells (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OwnVehicle.OwnVehicle — DECLARES_METHOD → OwnVehicle.OwnVehicle._avatar (Runtime class dictionary)
- OwnVehicle.OwnVehicle — DECLARES_METHOD → OwnVehicle.OwnVehicle._doLog (Runtime class dictionary)
- OwnVehicle.OwnVehicle — DECLARES_METHOD → OwnVehicle.OwnVehicle._entities (Runtime class dictionary)
- OwnVehicle.OwnVehicle — DECLARES_METHOD → OwnVehicle.OwnVehicle._serverTime (Runtime class dictionary)
- OwnVehicle.OwnVehicle — DECLARES_METHOD → OwnVehicle.OwnVehicle.initialUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicle — INHERITS → OwnVehicleBase.OwnVehicleBase (Runtime class __bases__)
- OwnVehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- OwnVehicle — IMPORTS → BattleReplay (Runtime module namespace reference)
- OwnVehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- OwnVehicle — IMPORTS → logging (Runtime module namespace reference)
- OwnVehicle — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:10Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 74 relationships.
