# vehicle_appearance.common_tank_appearance runtime API

- Module: vehicle_appearance.common_tank_appearance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:11Z
- Symbols: 489
- Resources: 0

## Runtime symbols

### vehicle_appearance.common_tank_appearance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "ActivateContext", 
    "AppearanceState", 
    "BigWorld", 
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CgfTankNodes", 
    "ColliderTypes", 
    "CommonTankAppearance", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DEFAULT_STICKERS_ALPHA", 
    "DeactivateContext", 
    "DebrisCrashedTrackComponent", 
    "DestroyContext", 
    "EffectSettings", 
    "EventManager", 
    "ExtraSlotsMapItem", 
    "GenericComponents", 
    "GunAnimators", 
    "Highlighter", 
    "HullAimingController", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "MATKIND_COUNT", 
    "MATKIND_COUNT_RANGE", 
    "MAX_DISTANCE", 
    "Math", 
    "ModelStatus", 
    "ModelsSetParams", 
    "NetworkFilters", 
    "Outfit", 
    "PartProperties", 
    "PrefabLoader", 
    "PrefabsMapItem", 
    "SafeEvent", 
    "SiegeEffectsController", 
    "TANK_FRICTION_EVENT", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "TankSoundObjectsIndexes", 
    "Triggers", 
    "UNKNOWN_RESPAWN_ID", 
    "UpdateContext", 
    "VEHICLE_PRIORITY_GROUP", 
    "VEHICLE_SIEGE_STATE", 
    "VariableStorageComponent", 
    "VehicleAppearanceComponent", 
    "VehicleDamageState", 
    "VehicleDecal", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "VehicleSlots", 
    "VehicleStickers", 
    "Vehicular", 
    "WHEELED_CHASSIS_PRIORITY_GROUP", 
    "WoT", 
    "_LOD_DISTANCE_EXHAUST", 
    "_LOD_DISTANCE_TRAIL_PARTICLES", 
    "_logger", 
    "absolute_import", 
    "bound_effects", 
    "calcEffectMaterialIndex", 
    "camouflages", 
    "createVehicleComposition", 
    "gEffectsDisabled", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "isPlayerAvatar", 
    "isSpawnedBot", 
    "logging", 
    "material_kinds", 
    "math", 
    "model_assembler", 
    "random", 
    "removeComposition", 
    "resolveGunPrefabEffects", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### vehicle_appearance.common_tank_appearance.ActivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ActivateContext(gameTime, appearanceComponent, collisions, lodCalculator, generalWheelsAnimator, tankWheelsAnimator, flyingInfoProvider, engineAudition, hullAimingController, detailedEngineState, dirtComponent, gearbox, suspension, leveredSuspension, collisionObstaclesCollector, tessellationCollisionSensor, suspensionSound, waterSensor, vehicleTracks, vehicleTraces, trackNodesAnimator, customEffectManager, terrainMatKindSensor, frictionAudition, crashedTracksController, highlighter)

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisionObstaclesCollector", 
    "collisions", 
    "crashedTracksController", 
    "customEffectManager", 
    "detailedEngineState", 
    "dirtComponent", 
    "engineAudition", 
    "flyingInfoProvider", 
    "frictionAudition", 
    "gameTime", 
    "gearbox", 
    "generalWheelsAnimator", 
    "highlighter", 
    "hullAimingController", 
    "leveredSuspension", 
    "lodCalculator", 
    "suspension", 
    "suspensionSound", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "tessellationCollisionSensor", 
    "trackNodesAnimator", 
    "vehicleTraces", 
    "vehicleTracks", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.ActivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext", 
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

### vehicle_appearance.common_tank_appearance.ActivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ActivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext", 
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

### vehicle_appearance.common_tank_appearance.ActivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ActivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext", 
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

### vehicle_appearance.common_tank_appearance.ActivateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.collisionObstaclesCollector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.crashedTracksController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 24

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 21

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.engineAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.frictionAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 23

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.gearbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.highlighter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 25

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.hullAimingController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.leveredSuspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.suspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.suspensionSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.tankWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.terrainMatKindSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 22

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.tessellationCollisionSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.trackNodesAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 20

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 19

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 18

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.ActivateContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 17

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

### vehicle_appearance.common_tank_appearance.AppearanceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicle_appearance.common_tank_appearance.CHASSIS_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MONOLITHIC", 
    "SEPARATE", 
    "TRACK_WITHIN_TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.CgfTankNodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "TANK_ROOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 144, 
  "attribute_names": [
    "_CommonTankAppearance__animatorCallback", 
    "_CommonTankAppearance__assembleNonDamagedOnly", 
    "_CommonTankAppearance__onEngineStateGearUp", 
    "_CommonTankAppearance__postSetupFilter", 
    "_CommonTankAppearance__shouldCreatePhysicalDestroyedTracks", 
    "_CommonTankAppearance__shouldUseTrackCrashWithDebris", 
    "_CommonTankAppearance__updateEffectsLOD", 
    "_CommonTankAppearance__updateModelStatus", 
    "_addCrashedTrack", 
    "_attachStickers", 
    "_calcWeaponEnergy", 
    "_connectCollider", 
    "_createStickers", 
    "_delCrashedTrack", 
    "_destroyStickers", 
    "_destroySystems", 
    "_detachStickers", 
    "_getShotEffectCompositionItems", 
    "_getShotEffectSlotName", 
    "_getTrackPairIndicesToDestroy", 
    "_getWheelsFilters", 
    "_initDirtComponent", 
    "_initDrivetrain", 
    "_initEngineAudition", 
    "_initLodLinks", 
    "_initWheelsLinks", 
    "_initiateRecoil", 
    "_onCameraChanged", 
    "_onEngineStart", 
    "_onRequestModelsRefresh", 
    "_periodicUpdate", 
    "_prepareOutfit", 
    "_setFashions", 
    "_setOutfit", 
    "_setupModels", 
    "_setupTracks", 
    "_startSystems", 
    "_stopEffects", 
    "_stopSystems", 
    "_updateAttachments", 
    "_updateCurrTerrainMatKinds", 
    "_vehicleColliderInfo", 
    "activate", 
    "actualize", 
    "attachments", 
    "boundEffects", 
    "burnoutLevel", 
    "changeEngineMode", 
    "changeSiegeState", 
    "collisionObstaclesCollector", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "construct", 
    "crashedTracksController", 
    "createVehicleComposition", 
    "customEffectManager", 
    "damageState", 
    "deactivate", 
    "destroy", 
    "detailedEngineState", 
    "detailedGunState", 
    "engineAudition", 
    "fashion", 
    "fashions", 
    "filter", 
    "flyingInfoProvider", 
    "frictionAudition", 
    "gearbox", 
    "getCurrentModelsSet", 
    "getTrackStates", 
    "getVehicle", 
    "getWheelsSteeringMax", 
    "gunAnimators", 
    "gunRecoil", 
    "hullAimingController", 
    "id", 
    "isActualVehicle", 
    "isAlive", 
    "isComponentsCreated", 
    "isCompositionReady", 
    "isConstructed", 
    "isCrewActive", 
    "isDestroyed", 
    "isFlying", 
    "isIgnoreEngineStart", 
    "isInWater", 
    "isLeftSideFlying", 
    "isObserver", 
    "isReady", 
    "isRightSideFlying", 
    "isTurretDetached", 
    "isUnderwater", 
    "leveredSuspension", 
    "maxTurretRotationSpeed", 
    "modelsSetParams", 
    "multiGunRecoil", 
    "onActivate", 
    "onComponentsCreate", 
    "onDeactivate", 
    "onDestroy", 
    "onSiegeStateChanged", 
    "onUnderWaterSwitch", 
    "onWaterSplash", 
    "outfit", 
    "playEffect", 
    "playEffectWithStopCallback", 
    "prerequisites", 
    "receiveShotImpulse", 
    "recoil", 
    "renderMode", 
    "resetSwingingAnimator", 
    "setCompositionReady", 
    "setGunRecoil", 
    "setIgnoreEngineStart", 
    "setSwingingAnimator", 
    "setUseEngStartControlIdle", 
    "setVehicleInfo", 
    "setupGunMatrixTargets", 
    "slotPrefabs", 
    "splineTracks", 
    "state", 
    "suspension", 
    "suspensionSound", 
    "swingingAnimator", 
    "terrainEffectMaterialNames", 
    "tessellationCollisionSensor", 
    "trackScrollController", 
    "tracks", 
    "transmissionSlip", 
    "turretDamaged", 
    "typeDescriptor", 
    "update", 
    "vRespawnID", 
    "vStrCD", 
    "vehicleStickers", 
    "vehicleTraces", 
    "waterHeight", 
    "waterSensor", 
    "weaponEnergy", 
    "wheelsAnimator", 
    "wheelsState", 
    "wheelsSteering"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__animatorCallback

- Kind: method
- Signature: (self, name, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly

- Kind: method
- Signature: (self, resourceRefs, isPlayer, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceRefs", 
      "isPlayer", 
      "queue"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter

- Kind: method
- Signature: (self, suspension, leveredSuspension)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "suspension", 
      "leveredSuspension"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris

- Kind: method
- Signature: (self, pairIndex, shouldCreateDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pairIndex", 
      "shouldCreateDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD

- Kind: method
- Signature: (self, lodCalculator, customEffectManager, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lodCalculator", 
      "customEffectManager", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._addCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isSideFlying, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "isSideFlying", 
      "hitPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._attachStickers

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._calcWeaponEnergy

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._createStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroyStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroySystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._detachStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectCompositionItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectSlotName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getTrackPairIndicesToDestroy

- Kind: method
- Signature: (self, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getWheelsFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDirtComponent

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDrivetrain

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initEngineAudition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initLodLinks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initWheelsLinks

- Kind: method
- Signature: (self, generalWheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "generalWheelsAnimator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initiateRecoil

- Kind: method
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunNodeName", 
      "gunFireNodeName", 
      "gunRecoil"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._onEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._onRequestModelsRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._periodicUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfitCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setFashions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fashions", 
      "isTurretDetached"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfitCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupTracks

- Kind: method
- Signature: (self, resourceRefs, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resourceRefs", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._startSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceDelete"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateAttachments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateCurrTerrainMatKinds

- Kind: method
- Signature: (self, terrainMatKindSensor, vehicleTraces)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "terrainMatKindSensor", 
      "vehicleTraces"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._vehicleColliderInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.activate

- Kind: method
- Signature: (self, parentUuid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentUuid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.actualize

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.boundEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.burnoutLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeEngineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "forceSwinging"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeSiegeState

- Kind: method
- Signature: (self, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisionObstaclesCollector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.construct

- Kind: method
- Signature: (self, isPlayer, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPlayer", 
      "resourceRefs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.crashedTracksController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.createVehicleComposition

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.damageState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedGunState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.engineAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.frictionAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.gearbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getCurrentModelsSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getTrackStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getWheelsSteeringMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunAnimators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunRecoil

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.hullAimingController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isActualVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isComponentsCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isConstructed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isIgnoreEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isInWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isLeftSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isRightSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isUnderwater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.leveredSuspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.maxTurretRotationSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.multiGunRecoil

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onComponentsCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDeactivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDestroy

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onUnderWaterSwitch

- Kind: method
- Signature: (self, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onWaterSplash

- Kind: method
- Signature: (self, waterHitPoint, isHeavySplash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "waterHitPoint", 
      "isHeavySplash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffect

- Kind: method
- Signature: (self, kind, *modifs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kind"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffectWithStopCallback

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo", 
      "renderMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "impulse"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.recoil

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.renderMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.resetSwingingAnimator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ready"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setGunRecoil

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setIgnoreEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setSwingingAnimator

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setUseEngStartControlIdle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useIdle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setVehicleInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setupGunMatrixTargets

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.splineTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspensionSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.swingingAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.terrainEffectMaterialNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.tessellationCollisionSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.trackScrollController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.tracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.transmissionSlip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.turretDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.update

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.vRespawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.vStrCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.weaponEnergy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsSteering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_CrashedTracksController__applyVisibilityMask", 
    "_CrashedTracksController__getEmptyTrackStates", 
    "_CrashedTracksController__hasCrashedTracks", 
    "_CrashedTracksController__isBrokenButDebris", 
    "_CrashedTracksController__loadModel", 
    "_CrashedTracksController__onModelLoaded", 
    "_CrashedTracksController__reset", 
    "_CrashedTracksController__resetBrokenTracks", 
    "_CrashedTracksController__setCrashedTrack", 
    "_CrashedTracksController__setupTrackAssembler", 
    "_CrashedTracksController__setupTracksHiding", 
    "activate", 
    "addCrashedTrack", 
    "deactivate", 
    "delCrashedTrack", 
    "destroy", 
    "domain", 
    "getPairsCnt", 
    "getTrackStates", 
    "hasDebris", 
    "isLeftTrackBroken", 
    "isRightTrackBroken", 
    "receiveShotImpulse", 
    "setVehicle", 
    "setVisible", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pairsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "side", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trackAssembler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resources"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "isBroken", 
      "hitPoint", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "hitPoint", 
      "isFlying", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "impulse"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibilityMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "trackScrolldelta", 
      "hasContact", 
      "matKindsUnderTrack", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "disableChassis", 
      "disableHull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "settingsFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "wheelsAnimator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wheelsAnimator", 
      "engineState", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CustomEffectManager"
}

### vehicle_appearance.common_tank_appearance.DEFAULT_STICKERS_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_appearance.common_tank_appearance.DeactivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DeactivateContext(appearanceComponent, collisions, shadowManager, flyingInfoProvider)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "flyingInfoProvider", 
    "shadowManager"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.DeactivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext", 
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

### vehicle_appearance.common_tank_appearance.DeactivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DeactivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext", 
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

### vehicle_appearance.common_tank_appearance.DeactivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DeactivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext", 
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

### vehicle_appearance.common_tank_appearance.DeactivateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext"
}

### vehicle_appearance.common_tank_appearance.DeactivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext"
}

### vehicle_appearance.common_tank_appearance.DeactivateContext.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext"
}

### vehicle_appearance.common_tank_appearance.DeactivateContext.shadowManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DeactivateContext"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_DEBRIS_COUNT", 
    "MAX_DEBRIS_COUNT", 
    "boundEffects", 
    "createDebrisGameObject", 
    "debrisDesc", 
    "debrisGameObject", 
    "domain", 
    "hitPoint", 
    "isLeft", 
    "isPlayer", 
    "modelsSet", 
    "pairIndex", 
    "removeDebrisGameObject", 
    "shouldCreateDebris", 
    "trackPairDesc", 
    "userVisible", 
    "vehicleDescriptor", 
    "vehicleFilter", 
    "vseVisible", 
    "wheelsGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.boundEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.createDebrisGameObject

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.pairIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.removeDebrisGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.shouldCreateDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.trackPairDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.wheelsGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DestroyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DestroyContext(appearanceComponent, vehicleTracks)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "vehicleTracks"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.DestroyContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext", 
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

### vehicle_appearance.common_tank_appearance.DestroyContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DestroyContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext", 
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

### vehicle_appearance.common_tank_appearance.DestroyContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DestroyContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext", 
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

### vehicle_appearance.common_tank_appearance.DestroyContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

### vehicle_appearance.common_tank_appearance.DestroyContext.vehicleTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

### vehicle_appearance.common_tank_appearance.EffectSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager"
}

### vehicle_appearance.common_tank_appearance.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "parentSlotName", 
    "slotName", 
    "transform"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.parentSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

### vehicle_appearance.common_tank_appearance.GunAnimators

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get", 
    "set", 
    "setup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.GunAnimators.get

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.GunAnimators", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.GunAnimators.set

- Kind: method
- Signature: (self, index, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.GunAnimators", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.GunAnimators.setup

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.GunAnimators", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/common_tank_appearance.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enable", 
      "forceSimpleEdge", 
      "afterSuspend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

### vehicle_appearance.common_tank_appearance.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

### vehicle_appearance.common_tank_appearance.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

### vehicle_appearance.common_tank_appearance.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

### vehicle_appearance.common_tank_appearance.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.HullAimingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleFilter", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_appearance.common_tank_appearance.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance.MATKIND_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance.MAX_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance.ModelStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRASHED", 
    "NORMAL"
  ], 
  "bases": []
}

### vehicle_appearance.common_tank_appearance.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams", 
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

### vehicle_appearance.common_tank_appearance.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams", 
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

### vehicle_appearance.common_tank_appearance.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams", 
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

### vehicle_appearance.common_tank_appearance.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

### vehicle_appearance.common_tank_appearance.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

### vehicle_appearance.common_tank_appearance.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

### vehicle_appearance.common_tank_appearance.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### vehicle_appearance.common_tank_appearance.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

### vehicle_appearance.common_tank_appearance.PartProperties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIGHLIGHTABLE", 
    "HIGHLIGHTBYVISUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.PrefabLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

### vehicle_appearance.common_tank_appearance.PrefabLoader._PrefabLoader__startPrefabLoad

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader._cancelPrefabLoadRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader._clearLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader._flushLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabLoader.loadPrefab

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.PrefabsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicle_appearance.common_tank_appearance.PrefabsMapItem.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabsMapItem"
}

### vehicle_appearance.common_tank_appearance.PrefabsMapItem.slot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabsMapItem"
}

### vehicle_appearance.common_tank_appearance.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### vehicle_appearance.common_tank_appearance.SiegeEffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.SiegeEffectsController._SiegeEffectsController__shake

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.TANK_FRICTION_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_appearance.common_tank_appearance.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### vehicle_appearance.common_tank_appearance.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.TankRenderMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARMOR_WIDTH_COLLISION", 
    "CLIENT_COLLISION", 
    "CRASH", 
    "CRASH_COLLISION", 
    "DISABLE", 
    "NORMAL", 
    "OVERLAY_COLLISION", 
    "SERVER_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.UNKNOWN_RESPAWN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance.UpdateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UpdateContext(appearanceComponent, lodCalculator, collisions, waterSensor, generalWheelsAnimator, tankWheelsAnimator, customEffectManager, detailedEngineState, vehicleTraces, terrainMatKindSensor, siegeEffects)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "customEffectManager", 
    "detailedEngineState", 
    "generalWheelsAnimator", 
    "lodCalculator", 
    "siegeEffects", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "vehicleTraces", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.UpdateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext", 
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

### vehicle_appearance.common_tank_appearance.UpdateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UpdateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext", 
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

### vehicle_appearance.common_tank_appearance.UpdateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UpdateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext", 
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

### vehicle_appearance.common_tank_appearance.UpdateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.siegeEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.tankWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.terrainMatKindSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.UpdateContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

### vehicle_appearance.common_tank_appearance.VEHICLE_PRIORITY_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE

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

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE", 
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

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE", 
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

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE", 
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

### vehicle_appearance.common_tank_appearance.VariableStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_appearance.common_tank_appearance.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant\n", 
    "kind": "native_callable"
  }
}

### vehicle_appearance.common_tank_appearance.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicle_appearance.common_tank_appearance.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.effect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.getState

- Kind: method
- Signature: (health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.getStateParams

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelExploded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelUndamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isDamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isExplodedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isSubmersionDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isUndamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

### vehicle_appearance.common_tank_appearance.VehicleDamageState.update

- Kind: method
- Signature: (self, health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DECALS_OFF", 
    "OCCLUSION_DECAL", 
    "_VehicleDecal__attach", 
    "_VehicleDecal__createDecal", 
    "_VehicleDecal__createDecals", 
    "_VehicleDecal__reattach", 
    "attach", 
    "create", 
    "destroy", 
    "detach", 
    "getDecalType", 
    "onSettingsChanged", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecal

- Kind: method
- Signature: (self, transform, applyToAll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transform", 
      "applyToAll"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecals

- Kind: method
- Signature: (self, decalType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decalType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__reattach

- Kind: method
- Signature: (self, decalType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decalType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.getDecalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleDecal.onSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicleDecal.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehiclePartsTuple(chassis, hull, turret, gun)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple", 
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

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple", 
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

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple", 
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

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraMode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "oldCompoundModel", 
      "newCompoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleSlots

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_VehicleStickers__addChildPartDamageSticker", 
    "_VehicleStickers__addDamageStickerGO", 
    "_VehicleStickers__addParametrizedDamageSticker", 
    "_VehicleStickers__delParametrizedDamageSticker", 
    "_VehicleStickers__getDamageStickerGoByNetworkId", 
    "_VehicleStickers__getInsigniaAttachNode", 
    "_VehicleStickers__getSlotGoByComponentIdx", 
    "_VehicleStickers__setAlpha", 
    "_VehicleStickers__setShow", 
    "_createComponentSlots", 
    "_createDebugStickerPacks", 
    "_createGunSlots", 
    "_createStickerPacks", 
    "_filterClanEmblems", 
    "_hasModelsSetClanSlots", 
    "_mtvm_original_createStickerPacks", 
    "addDamageSticker", 
    "alpha", 
    "attach", 
    "attachInsigniaReceiverStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detach", 
    "getCurrentInsigniaRank", 
    "getStickerPack", 
    "processPendingDamageStickers", 
    "setClanID", 
    "setInsigniaRank", 
    "show", 
    "unbindReceiver"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "stickerID", 
      "data", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addDamageStickerGO

- Kind: method
- Signature: (code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "code", 
      "stickerID", 
      "data", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "code", 
      "prefabEffIndex", 
      "hitType", 
      "data", 
      "collisionComponent", 
      "isCompositionReady", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Kind: method
- Signature: (code, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Kind: method
- Signature: (self, insigniaType, isDamaged, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "insigniaType", 
      "isDamaged", 
      "compoundModel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setShow

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._createComponentSlots

- Kind: method
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicleDesc", 
      "showEmblemsOnGun", 
      "modelsSet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._createDebugStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDesc", 
      "outfit", 
      "insigniaRank"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._createGunSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicleDesc", 
      "modelsSet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDesc", 
      "outfit", 
      "insigniaRank"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_tank_visual_minimal/mod_m_tank_visual_minimal.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._filterClanEmblems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "emblemSlots", 
      "modelsSet", 
      "skipDefault"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._hasModelsSetClanSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicleDesc", 
      "modelsSet"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers._mtvm_original_createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDesc", 
      "outfit", 
      "insigniaRank"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "code", 
      "stickerID", 
      "prefabEffIndex", 
      "data", 
      "collisionComponent", 
      "isCompositionReady", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.alpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "compoundModel", 
      "isDamaged", 
      "showDamageStickers", 
      "isDetachedTurret", 
      "attachChildPart", 
      "collisionComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.attachInsigniaReceiverStickers

- Kind: method
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehiclePart", 
      "modelLink", 
      "offsetToRootMatrix", 
      "componentID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.bindReceiver

- Kind: method
- Signature: (self, partIdx, receiverId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIdx", 
      "receiverId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.getCurrentInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.getStickerPack

- Kind: method
- Signature: (self, packType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.processPendingDamageStickers

- Kind: method
- Signature: (self, collisionComponent, isCompositionReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collisionComponent", 
      "isCompositionReady"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.setClanID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.setInsigniaRank

- Kind: method
- Signature: (self, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "insigniaRank"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.show

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

### vehicle_appearance.common_tank_appearance.VehicleStickers.unbindReceiver

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/VehicleStickers.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.WHEELED_CHASSIS_PRIORITY_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_appearance.common_tank_appearance._LOD_DISTANCE_EXHAUST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_appearance.common_tank_appearance._LOD_DISTANCE_TRAIL_PARTICLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_appearance.common_tank_appearance._logger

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

### vehicle_appearance.common_tank_appearance.calcEffectMaterialIndex

- Kind: function
- Signature: (matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "matKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.createVehicleComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "gameObject", 
      "vehicleGameObject", 
      "prefabMap", 
      "followNodes", 
      "extraSlots", 
      "dynSlotNodes", 
      "extraSlotComponents", 
      "queue"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:CGF.GameObject>", 
      "", 
      "True", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.gEffectsDisabled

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
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.getExtraSlotMap

- Kind: function
- Signature: (vDesc, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDesc", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.getObjectSlots

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.isPlayerAvatar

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

### vehicle_appearance.common_tank_appearance.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.removeComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.resolveGunPrefabEffects

- Kind: function
- Signature: (gunPrefabEffects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunPrefabEffects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.common_tank_appearance.viewitems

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

### vehicle_appearance.common_tank_appearance.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_appearance.common_tank_appearance.xrange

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

- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ActivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ActivateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ActivateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.engineAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.frictionAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.gameTime (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.gearbox (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.highlighter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.hullAimingController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.suspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.suspensionSound (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.trackNodesAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ActivateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.AppearanceState — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CHASSIS_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CgfTankNodes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__animatorCallback (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._attachStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._calcWeaponEnergy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._connectCollider (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._createStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroyStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroySystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._detachStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectCompositionItems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectSlotName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._getTrackPairIndicesToDestroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDrivetrain (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initEngineAudition (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initLodLinks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initWheelsLinks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._onEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._onRequestModelsRefresh (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._setFashions (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._setOutfit (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupModels (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._startSystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopEffects (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopSystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateAttachments (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateCurrTerrainMatKinds (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.actualize (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeEngineMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeSiegeState (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeVehicleHeight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.construct (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.createVehicleComposition (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.getCurrentModelsSet (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.getTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.getVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isIgnoreEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.multiGunRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onActivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onComponentsCreate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDeactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDestroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffect (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffectWithStopCallback (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.prerequisites (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.recoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.resetSwingingAnimator (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setCompositionReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setGunRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setIgnoreEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setSwingingAnimator (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setUseEngStartControlIdle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.turretDamaged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CommonTankAppearance.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.attachments (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.boundEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.compoundModel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.damageState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedGunState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.engineAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashion (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.filter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.frictionAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.gearbox (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunAnimators (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunRecoil (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.hullAimingController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.id (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isAlive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isComponentsCreated (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCompositionReady (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isConstructed (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCrewActive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isDestroyed (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isInWater (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isLeftSideFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isObserver (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isRightSideFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isTurretDetached (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.isUnderwater (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.modelsSetParams (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.outfit (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.renderMode (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.slotPrefabs (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.splineTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspensionSound (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.swingingAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.terrainEffectMaterialNames (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.trackScrollController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.tracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.transmissionSlip (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.typeDescriptor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.vRespawnID (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.vStrCD (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleStickers (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterHeight (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.weaponEnergy (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.CustomEffectManager.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DeactivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DeactivateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DeactivateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DeactivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DeactivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DeactivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DeactivateContext.shadowManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DestroyContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DestroyContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DestroyContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.DestroyContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DestroyContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DestroyContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.DestroyContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DestroyContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.EffectSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.EventManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.EventManager.clear (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.EventManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.EventManager.register (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.EventManager — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.EventManager.hasAnyListener (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.parentSlotName (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.slotName (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.transform (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.GunAnimators — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.GunAnimators.get (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.GunAnimators — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.GunAnimators.set (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.GunAnimators — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.GunAnimators.setup (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.GunAnimators — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.highlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Highlighter.isOn (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Highlighter.status (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.HullAimingController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.HullAimingController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.HullAimingController.setData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ModelsSetParams._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.ModelsSetParams.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit._construct (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit._validateVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.adjust (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.clear (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.containers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.copy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.customizationDisplayType (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.diff (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.discard (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.getContainer (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.has (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.invalidate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.invalidateItemsCounter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.isEmpty (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.isEqual (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.items (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.itemsFull (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.pack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.patch (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.removePreview (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.removeStyle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.setContainer (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.setProgressionLevel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.setSerialNumber (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.slots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.Outfit.slotsData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.chassis (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.gun (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.hull (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.id (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.itemsCounter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.misc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.modelsSet (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.progressionLevel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.serialNumber (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.style (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.turret (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.Outfit.vehicleCD (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.PartProperties — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader._destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader.isReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.PrefabLoader.loadPrefab (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader — INHERITS → cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.PrefabsMapItem.path (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.PrefabsMapItem.slot (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankPartIndexes — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankPartNames — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankPartNames — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankRenderMode — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.UpdateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.UpdateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.UpdateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.siegeEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.UpdateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.getState (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.getStateParams (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDamageState.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.effect (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isAlive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewActive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.modelState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleDamageState.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecal (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecals (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__reattach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.create (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.detach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.getDecalType (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleDecal.onSettingsChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleSlots — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._createComponentSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._createGunSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._createStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.addDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.bindReceiver (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.delDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.detach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.getStickerPack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.setClanID (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_METHOD → vehicle_appearance.common_tank_appearance.VehicleStickers.unbindReceiver (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleStickers.alpha (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleStickers — DECLARES_PROPERTY → vehicle_appearance.common_tank_appearance.VehicleStickers.show (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_appearance.common_tank_appearance — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → Math (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → NetworkFilters (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → Triggers (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → WoT (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → helpers.bound_effects (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → logging (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → material_kinds (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → math (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → random (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → typing (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → vehicle_systems.camouflages (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance — IMPORTS → vehicle_systems.model_assembler (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:11Z | runtime_introspection | Read-only REPL inventory: 489 symbols and 480 relationships.
