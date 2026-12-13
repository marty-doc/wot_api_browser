# vehicle_systems.appearance_cache runtime API

- Module: vehicle_systems.appearance_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:23Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### vehicle_systems.appearance_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AppearanceCache", 
    "BigWorld", 
    "CompoundAppearance", 
    "Event", 
    "IAppearanceCache", 
    "SoftException", 
    "_AssemblerData", 
    "_LoadInfo", 
    "_logger", 
    "absolute_import", 
    "functools", 
    "loadingPriority", 
    "logging", 
    "namedtuple", 
    "viewvalues"
  ]
}

### vehicle_systems.appearance_cache.AppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_AppearanceCache__appearanceCache", 
    "_AppearanceCache__arena", 
    "_AppearanceCache__assemblerCache", 
    "_AppearanceCache__construct", 
    "_AppearanceCache__load", 
    "_AppearanceCache__loadingAssemblerQueue", 
    "_AppearanceCache__makeUniqueKey", 
    "_AppearanceCache__onAppearanceLoaded", 
    "_AppearanceCache__onResourceLoaded", 
    "_AppearanceCache__validateAppearanceCache", 
    "_AppearanceCache__validateResourceCache", 
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "skeletons.vehicle_appearance_cache.IAppearanceCache"
  ]
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__construct

- Kind: method
- Signature: (self, key, onFinishedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__makeUniqueKey

- Kind: method
- Signature: (vehID, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onAppearanceLoaded

- Kind: method
- Signature: (self, key, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onResourceLoaded

- Kind: method
- Signature: (self, compactDescr, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateAppearanceCache

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateResourceCache

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.AppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

### vehicle_systems.appearance_cache.CompoundAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "_CompoundAppearance__activateOnModelUpdate", 
    "_CompoundAppearance__applyVehicleOutfit", 
    "_CompoundAppearance__arenaPeriodChanged", 
    "_CompoundAppearance__attachTerrainCircle", 
    "_CompoundAppearance__createTerrainCircle", 
    "_CompoundAppearance__destroyEngineAudition", 
    "_CompoundAppearance__linkCompound", 
    "_CompoundAppearance__onCrewKilled", 
    "_CompoundAppearance__onModelsRefresh", 
    "_CompoundAppearance__prepareSystemsForDamagedVehicle", 
    "_CompoundAppearance__processPostmortemComponents", 
    "_CompoundAppearance__reparentEffects", 
    "_CompoundAppearance__requestModelsRefresh", 
    "_CompoundAppearance__setTurbochargerSound", 
    "_CompoundAppearance__updateClanSticker", 
    "_CompoundAppearance__updateInsigniaSticker", 
    "_CompoundAppearance__updateStickers", 
    "_CompoundAppearance__updateTransmissionScroll", 
    "_CompoundAppearance__vehicleUpdated", 
    "_attachStickers", 
    "_getWheelsFilters", 
    "_initDirtComponent", 
    "_initiateRecoil", 
    "_mtvm_original_prepareOutfit", 
    "_onCameraChanged", 
    "_onEngineStart", 
    "_periodicUpdate", 
    "_prepareOutfit", 
    "_startSystems", 
    "_vehicleColliderInfo", 
    "addCameraCollider", 
    "addCrashedTrack", 
    "addDamageSticker", 
    "addSimulatedCrashedTrack", 
    "addTempGameObject", 
    "burnoutLevel", 
    "changeDrawPassVisibility", 
    "changeVisibility", 
    "computeFullVehicleLength", 
    "construct", 
    "deactivate", 
    "delCrashedTrack", 
    "deviceStateChanged", 
    "disableCustomEffects", 
    "getBounds", 
    "getWheelsSteeringMax", 
    "hideTerrainCircle", 
    "highlighter", 
    "isActualVehicle", 
    "isTerrainCircleVisible", 
    "maxTurretRotationSpeed", 
    "onActivate", 
    "onChassisDestroySound", 
    "onDeactivate", 
    "onDestroy", 
    "onEngineDamageRisk", 
    "onFriction", 
    "onUnderWaterSwitch", 
    "onVehicleHealthChanged", 
    "onWaterSplash", 
    "receiveShotImpulse", 
    "removeCameraCollider", 
    "removeDamageSticker", 
    "removeTempGameObject", 
    "removeTempGameObjectIfExists", 
    "setVehicle", 
    "setVehicleInfo", 
    "setupGunMatrixTargets", 
    "showAmmoBayEffect", 
    "showStickers", 
    "showTerrainCircle", 
    "stopSwinging", 
    "turretDamaged", 
    "updateDirt", 
    "updateTracksScroll", 
    "updateTurretVisibility", 
    "wheelsState", 
    "wheelsSteering"
  ], 
  "bases": [
    "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
  ]
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__activateOnModelUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__applyVehicleOutfit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__arenaPeriodChanged

- Kind: method
- Signature: (self, period, *otherArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__attachTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__createTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__destroyEngineAudition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__linkCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onCrewKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onModelsRefresh

- Kind: method
- Signature: (self, modelState, resourceList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle

- Kind: method
- Signature: (self, vehicle, isTurretDetached, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__processPostmortemComponents

- Kind: method
- Signature: (self, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__reparentEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__requestModelsRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__setTurbochargerSound

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateClanSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateInsigniaSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateTransmissionScroll

- Kind: method
- Signature: (self, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__vehicleUpdated

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._attachStickers

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._getWheelsFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._initDirtComponent

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._initiateRecoil

- Kind: method
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._mtvm_original_prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._onEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._periodicUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._startSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance._vehicleColliderInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.addCameraCollider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.addDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.addSimulatedCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.addTempGameObject

- Kind: method
- Signature: (self, component, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.burnoutLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.changeDrawPassVisibility

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.changeVisibility

- Kind: method
- Signature: (self, modelVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.construct

- Kind: method
- Signature: (self, isPlayer, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.delCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.deviceStateChanged

- Kind: method
- Signature: (self, deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.disableCustomEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.getWheelsSteeringMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.hideTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.highlighter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.isActualVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.isTerrainCircleVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.maxTurretRotationSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onChassisDestroySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onDeactivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onDestroy

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onEngineDamageRisk

- Kind: method
- Signature: (self, risk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onFriction

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onUnderWaterSwitch

- Kind: method
- Signature: (self, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onVehicleHealthChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.onWaterSplash

- Kind: method
- Signature: (self, waterHitPoint, isHeavySplash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.removeDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObject

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObjectIfExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicleInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.setupGunMatrixTargets

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.showStickers

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.showTerrainCircle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.stopSwinging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.turretDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.updateDirt

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.updateTracksScroll

- Kind: method
- Signature: (self, leftScroll, rightScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.updateTurretVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.wheelsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.CompoundAppearance.wheelsSteering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

### vehicle_systems.appearance_cache.IAppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.appearance_cache.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

### vehicle_systems.appearance_cache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### vehicle_systems.appearance_cache._AssemblerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AssemblerData(appearance, typeDescr, prereqsNames)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearance", 
    "prereqsNames", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.appearance_cache._AssemblerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._AssemblerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AssemblerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._AssemblerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AssemblerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._AssemblerData.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._AssemblerData.prereqsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._AssemblerData.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

### vehicle_systems.appearance_cache._LoadInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "appearance", 
    "destroy", 
    "onConstructed", 
    "taskId", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.appearance_cache._LoadInfo.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._LoadInfo"
}

### vehicle_systems.appearance_cache._logger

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

### vehicle_systems.appearance_cache.loadingPriority

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.appearance_cache.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.appearance_cache.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__construct (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__load (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__makeUniqueKey (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onAppearanceLoaded (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onResourceLoaded (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateAppearanceCache (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateResourceCache (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.clear (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.getAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.loadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.removeAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.stopLoading (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.AppearanceCache.unloadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache — INHERITS → skeletons.vehicle_appearance_cache.IAppearanceCache (Runtime class __bases__)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__activateOnModelUpdate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__applyVehicleOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__arenaPeriodChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__attachTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__createTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__destroyEngineAudition (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__linkCompound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onCrewKilled (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onModelsRefresh (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__processPostmortemComponents (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__reparentEffects (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__requestModelsRefresh (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__setTurbochargerSound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateClanSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateInsigniaSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateTransmissionScroll (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__vehicleUpdated (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._mtvm_original_prepareOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.addCameraCollider (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.addDamageSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.addSimulatedCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.addTempGameObject (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.changeDrawPassVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.changeVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.construct (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.deviceStateChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.disableCustomEffects (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.getBounds (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.hideTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onChassisDestroySound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onEngineDamageRisk (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onFriction (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onVehicleHealthChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.removeCameraCollider (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.removeDamageSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObject (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObjectIfExists (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.setVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.showAmmoBayEffect (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.showStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.showTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.stopSwinging (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.updateDirt (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.updateTracksScroll (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_METHOD → vehicle_systems.appearance_cache.CompoundAppearance.updateTurretVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance.highlighter (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance.isTerrainCircleVisible (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.appearance_cache.CompoundAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance — INHERITS → vehicle_appearance.common_tank_appearance.CommonTankAppearance (Runtime class __bases__)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.clear (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.getAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.loadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.removeAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.stopLoading (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — DECLARES_METHOD → vehicle_systems.appearance_cache.IAppearanceCache.unloadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.appearance_cache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_METHOD → vehicle_systems.appearance_cache._AssemblerData._asdict (Runtime class dictionary)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_METHOD → vehicle_systems.appearance_cache._AssemblerData._make (Runtime class dictionary)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_METHOD → vehicle_systems.appearance_cache._AssemblerData._replace (Runtime class dictionary)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_PROPERTY → vehicle_systems.appearance_cache._AssemblerData.appearance (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_PROPERTY → vehicle_systems.appearance_cache._AssemblerData.prereqsNames (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData — DECLARES_PROPERTY → vehicle_systems.appearance_cache._AssemblerData.typeDescr (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.appearance_cache._LoadInfo — DECLARES_METHOD → vehicle_systems.appearance_cache._LoadInfo.destroy (Runtime class dictionary)
- vehicle_systems.appearance_cache._LoadInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.appearance_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.appearance_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.appearance_cache — IMPORTS → Event (Runtime module namespace reference)
- vehicle_systems.appearance_cache — IMPORTS → functools (Runtime module namespace reference)
- vehicle_systems.appearance_cache — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:23Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 115 relationships.
