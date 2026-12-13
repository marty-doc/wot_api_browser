# SimulatedVehicle runtime API

- Module: SimulatedVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:57Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### SimulatedVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "C_INVALID_NETWORK_OBJECT_ID", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageFromShotDecoder", 
    "Event", 
    "IAppearanceCache", 
    "Math", 
    "SPECIAL_VEHICLE_HEALTH", 
    "SimulatedVehicle", 
    "TankPartIndexes", 
    "VEHICLE_HIT_EFFECT", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleAppearanceCacheInfo", 
    "VehicleBase", 
    "_SimulatedVehicleSpeedProvider", 
    "_UNSPOTTED_CONE_LENGTH_SCALE", 
    "_UNSPOTTED_CONE_WIDTH_SCALE", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "createWheelFilters", 
    "dependency", 
    "isAutoShootGun", 
    "logging", 
    "partial", 
    "setDamageSticker", 
    "vehicle_getter", 
    "vehicles"
  ]
}

### SimulatedVehicle.C_INVALID_NETWORK_OBJECT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SimulatedVehicle.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SimulatedVehicle.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SimulatedVehicle.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

### SimulatedVehicle.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### SimulatedVehicle.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.Event"
}

### SimulatedVehicle.IAppearanceCache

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

### SimulatedVehicle.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AMMO_BAY_DESTROYED", 
    "AMMO_BAY_EXPLODED", 
    "DESTR_BY_FALL_RAMMING", 
    "FUEL_EXPLODED", 
    "IS_AMMO_BAY_DESTROYED", 
    "IS_AMMO_BAY_EXPLODED", 
    "IS_DESTR_BY_FALL_RAMMING", 
    "IS_FUEL_EXPLODED", 
    "IS_TURRET_DETACHED", 
    "TURRET_DETACHED"
  ], 
  "bases": []
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

### SimulatedVehicle.SimulatedVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_CONE_SIZE", 
    "_SimulatedVehicle__appearanceCache", 
    "_SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot", 
    "_SimulatedVehicle__decodeAndAddSticker", 
    "_SimulatedVehicle__onActivateAppearance", 
    "_SimulatedVehicle__onAppearanceReady", 
    "_SimulatedVehicle__resetAppearance", 
    "_SimulatedVehicle__showDamageStickers", 
    "_SimulatedVehicle__startVisual", 
    "_SimulatedVehicle__stopExtras", 
    "_createAppearance", 
    "addModel", 
    "appearanceCacheID", 
    "delModel", 
    "getDynAttachments", 
    "getMatinfo", 
    "getMaxComponentIndex", 
    "getSimulatedSteeringDataLink", 
    "gunFireMatrix", 
    "gunOriginMatrix", 
    "gunPitch", 
    "health", 
    "isTurretDetached", 
    "isTurretMarkedForDetachment", 
    "maxHealth", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "showKillingSticker", 
    "stopVisual", 
    "turretYaw", 
    "updateBrokenTracks"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "SimulatedVehicle.VehicleBase"
  ]
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot

- Kind: method
- Signature: (self, shotPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__decodeAndAddSticker

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__showDamageStickers

- Kind: method
- Signature: (self, stickers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle._createAppearance

- Kind: method
- Signature: (self, entityID, forceReloading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.appearanceCacheID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.getDynAttachments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.getMaxComponentIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.getSimulatedSteeringDataLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.gunFireMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.gunOriginMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.showKillingSticker

- Kind: method
- Signature: (self, shellCompactDescr, isArmorPierced, hitPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.SimulatedVehicle.updateBrokenTracks

- Kind: method
- Signature: (self, trackStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

### SimulatedVehicle.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SimulatedVehicle.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.TankPartIndexes"
}

### SimulatedVehicle.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### SimulatedVehicle.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_HIT_EFFECT"
}

### SimulatedVehicle.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### SimulatedVehicle.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

### SimulatedVehicle.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

### SimulatedVehicle.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### SimulatedVehicle.VehicleAppearanceCacheInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.entityGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.outfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.respawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleAppearanceCacheInfo.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

### SimulatedVehicle.VehicleBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initAdditionalFilters", 
    "getOptionalDevices", 
    "getSpeed", 
    "isAlive", 
    "isCrewActive", 
    "isEnteringWorld", 
    "isOnFire", 
    "isWheeledTech", 
    "showCollisionEffect", 
    "speedInfo", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SimulatedVehicle.VehicleBase._initAdditionalFilters

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle._SimulatedVehicleSpeedProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SimulatedVehicleSpeedProvider__value", 
    "reset", 
    "set", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SimulatedVehicle._SimulatedVehicleSpeedProvider.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

### SimulatedVehicle._SimulatedVehicleSpeedProvider.set

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

### SimulatedVehicle._SimulatedVehicleSpeedProvider.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

### SimulatedVehicle._UNSPOTTED_CONE_LENGTH_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SimulatedVehicle._UNSPOTTED_CONE_WIDTH_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SimulatedVehicle._logger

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

### SimulatedVehicle.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SimulatedVehicle.createWheelFilters

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SimulatedVehicle.isAutoShootGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SimulatedVehicle.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SimulatedVehicle.setDamageSticker

- Kind: function
- Signature: (sticker, effectsIndex, prefabEffIndex, isPierced)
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

- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — DECLARES_METHOD → SimulatedVehicle.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.Event — DECLARES_METHOD → SimulatedVehicle.Event.clear (Runtime class dictionary)
- SimulatedVehicle.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.clear (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.getAppearance (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.loadResources (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.removeAppearance (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.stopLoading (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — DECLARES_METHOD → SimulatedVehicle.IAppearanceCache.unloadResources (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__decodeAndAddSticker (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onActivateAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onAppearanceReady (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__resetAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__showDamageStickers (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__startVisual (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__stopExtras (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle._createAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.addModel (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.delModel (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.getDynAttachments (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.getMatinfo (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.getMaxComponentIndex (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.getSimulatedSteeringDataLink (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.gunFireMatrix (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.gunOriginMatrix (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.onEnterWorld (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.onLeaveWorld (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.showKillingSticker (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.stopVisual (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_METHOD → SimulatedVehicle.SimulatedVehicle.updateBrokenTracks (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.appearanceCacheID (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.gunPitch (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.health (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.isTurretDetached (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.maxHealth (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — DECLARES_PROPERTY → SimulatedVehicle.SimulatedVehicle.turretYaw (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- SimulatedVehicle.SimulatedVehicle — INHERITS → SimulatedVehicle.VehicleBase (Runtime class __bases__)
- SimulatedVehicle.TankPartIndexes — DECLARES_METHOD → SimulatedVehicle.TankPartIndexes.getName (Runtime class dictionary)
- SimulatedVehicle.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.VEHICLE_HIT_EFFECT — DECLARES_METHOD → SimulatedVehicle.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → SimulatedVehicle.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → SimulatedVehicle.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE — DECLARES_METHOD → SimulatedVehicle.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → SimulatedVehicle.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → SimulatedVehicle.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_METHOD → SimulatedVehicle.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → SimulatedVehicle.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase._initAdditionalFilters (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase.getOptionalDevices (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase.getSpeed (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase.isAlive (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase.isOnFire (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_METHOD → SimulatedVehicle.VehicleBase.showCollisionEffect (Runtime class dictionary)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.isCrewActive (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.isEnteringWorld (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.isWheeledTech (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.speedInfo (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.wheelsScrollFilters (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.wheelsScrollSmoothed (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.wheelsSteeringFilters (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — DECLARES_PROPERTY → SimulatedVehicle.VehicleBase.wheelsSteeringSmoothed (Runtime property descriptor)
- SimulatedVehicle.VehicleBase — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle._SimulatedVehicleSpeedProvider — DECLARES_METHOD → SimulatedVehicle._SimulatedVehicleSpeedProvider.reset (Runtime class dictionary)
- SimulatedVehicle._SimulatedVehicleSpeedProvider — DECLARES_METHOD → SimulatedVehicle._SimulatedVehicleSpeedProvider.set (Runtime class dictionary)
- SimulatedVehicle._SimulatedVehicleSpeedProvider — DECLARES_PROPERTY → SimulatedVehicle._SimulatedVehicleSpeedProvider.value (Runtime property descriptor)
- SimulatedVehicle._SimulatedVehicleSpeedProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- SimulatedVehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- SimulatedVehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → CGF (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → Math (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → items.vehicles (Runtime module namespace reference)
- SimulatedVehicle — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:57Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 103 relationships.
