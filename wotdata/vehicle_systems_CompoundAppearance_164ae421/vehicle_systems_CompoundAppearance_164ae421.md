# vehicle_systems.CompoundAppearance runtime API

- Module: vehicle_systems.CompoundAppearance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:23Z
- Symbols: 398
- Resources: 0

## Runtime symbols

### vehicle_systems.CompoundAppearance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "AppearanceDeactivatedEvent", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "CommonTankAppearance", 
    "Compound", 
    "CompoundAppearance", 
    "CompoundHolder", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DIRT_UPDATE_MIN_TIME", 
    "DamageFromShotDecoder", 
    "EffectSettings", 
    "Event", 
    "GenericComponents", 
    "Highlighter", 
    "HullAimingController", 
    "IntEnum", 
    "LOG_ERROR", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "PartsGameObjects", 
    "ReparentToRootOnHierarchyDestroy", 
    "ShakeReason", 
    "SiegeEffectsController", 
    "SoundGroups", 
    "SpecialKeyPointNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankSoundObjectsIndexes", 
    "TerrainCircleComponent", 
    "UpdateDirtContext", 
    "VehicleAppearanceComponent", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "Vehicular", 
    "_ActivationState", 
    "_CAMOUFLAGE_MIN_INTENSITY", 
    "_DIRT_ALPHA", 
    "_GUN_RECOIL_NODE_NAME", 
    "_MIN_DEPTH_FOR_HEAVY_SPLASH", 
    "_MOVE_THROUGH_WATER_SOUND", 
    "_PERIODIC_TIME_DIRT", 
    "_PITCH_SWINGING_MODIFIERS", 
    "_PostmortemContext", 
    "_ROOT_NODE_NAME", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "constants", 
    "division", 
    "engine_state", 
    "findFirst", 
    "items", 
    "loadingPriority", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "model_assembler", 
    "partial", 
    "range", 
    "removeComposition", 
    "tan", 
    "typing"
  ]
}

### vehicle_systems.CompoundAppearance.AppearanceDeactivatedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance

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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__animatorCallback

- Kind: method
- Signature: (self, name, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly

- Kind: method
- Signature: (self, resourceRefs, isPlayer, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter

- Kind: method
- Signature: (self, suspension, leveredSuspension)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris

- Kind: method
- Signature: (self, pairIndex, shouldCreateDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD

- Kind: method
- Signature: (self, lodCalculator, customEffectManager, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._addCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isSideFlying, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._attachStickers

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._calcWeaponEnergy

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._createStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._destroyStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._destroySystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._detachStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectCompositionItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectSlotName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getTrackPairIndicesToDestroy

- Kind: method
- Signature: (self, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getWheelsFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initDirtComponent

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initDrivetrain

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initEngineAudition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initLodLinks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initWheelsLinks

- Kind: method
- Signature: (self, generalWheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initiateRecoil

- Kind: method
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onRequestModelsRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._periodicUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setFashions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setupModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setupTracks

- Kind: method
- Signature: (self, resourceRefs, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._startSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._stopEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._stopSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._updateAttachments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._updateCurrTerrainMatKinds

- Kind: method
- Signature: (self, terrainMatKindSensor, vehicleTraces)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance._vehicleColliderInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.activate

- Kind: method
- Signature: (self, parentUuid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.actualize

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.boundEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.burnoutLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.changeEngineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.changeSiegeState

- Kind: method
- Signature: (self, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.collisionObstaclesCollector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.construct

- Kind: method
- Signature: (self, isPlayer, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.crashedTracksController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.createVehicleComposition

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.damageState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedGunState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.engineAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.frictionAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gearbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getCurrentModelsSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getTrackStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getWheelsSteeringMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gunAnimators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gunRecoil

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.hullAimingController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isActualVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isComponentsCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isConstructed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isIgnoreEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isInWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isLeftSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isRightSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isUnderwater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.leveredSuspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.maxTurretRotationSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.multiGunRecoil

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onComponentsCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onDeactivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onDestroy

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onUnderWaterSwitch

- Kind: method
- Signature: (self, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onWaterSplash

- Kind: method
- Signature: (self, waterHitPoint, isHeavySplash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffect

- Kind: method
- Signature: (self, kind, *modifs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffectWithStopCallback

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.recoil

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.renderMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.resetSwingingAnimator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setGunRecoil

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setIgnoreEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setSwingingAnimator

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setUseEngStartControlIdle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setVehicleInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setupGunMatrixTargets

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.splineTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.suspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.suspensionSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.swingingAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.terrainEffectMaterialNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.tessellationCollisionSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.trackScrollController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.tracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.transmissionSlip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.turretDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.update

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance", 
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

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vRespawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vStrCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.waterHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.weaponEnergy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsSteering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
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

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__activateOnModelUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__applyVehicleOutfit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__arenaPeriodChanged

- Kind: method
- Signature: (self, period, *otherArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__attachTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__createTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__destroyEngineAudition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__linkCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onCrewKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onModelsRefresh

- Kind: method
- Signature: (self, modelState, resourceList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modelState", 
      "resourceList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle

- Kind: method
- Signature: (self, vehicle, isTurretDetached, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "isTurretDetached", 
      "postmrtCtx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__processPostmortemComponents

- Kind: method
- Signature: (self, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postmrtCtx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__reparentEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__requestModelsRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__setTurbochargerSound

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateClanSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateInsigniaSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateTransmissionScroll

- Kind: method
- Signature: (self, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wheelsAnimator"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__vehicleUpdated

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._attachStickers

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisionComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._getWheelsFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._initDirtComponent

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._initiateRecoil

- Kind: method
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunNodeName", 
      "gunFireNodeName", 
      "gunRecoil"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._mtvm_original_prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfitCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "currentVehicleId"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._onEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._periodicUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfitCD"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_tank_visual_minimal/mod_m_tank_visual_minimal.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._startSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance._vehicleColliderInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.addCameraCollider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.addDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "code", 
      "stickerID", 
      "prefabEffIndex", 
      "data", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.addSimulatedCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "trackInAir", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.addTempGameObject

- Kind: method
- Signature: (self, component, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.burnoutLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.changeDrawPassVisibility

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibilityMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.changeVisibility

- Kind: method
- Signature: (self, modelVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.construct

- Kind: method
- Signature: (self, isPlayer, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPlayer", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.delCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.deviceStateChanged

- Kind: method
- Signature: (self, deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.disableCustomEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.getWheelsSteeringMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.hideTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.highlighter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.isActualVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.isTerrainCircleVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.maxTurretRotationSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onChassisDestroySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isLeft", 
      "destroy", 
      "wheelsIdx", 
      "trackPairIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1", 
      "0"
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onDeactivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onDestroy

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onEngineDamageRisk

- Kind: method
- Signature: (self, risk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "risk"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onFriction

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "otherID", 
      "frictionPoint", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onUnderWaterSwitch

- Kind: method
- Signature: (self, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isUnderWater"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onVehicleHealthChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showEffects"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.onWaterSplash

- Kind: method
- Signature: (self, waterHitPoint, isHeavySplash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "waterHitPoint", 
      "isHeavySplash"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "impulse"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObject

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObjectIfExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicleInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.setupGunMatrixTargets

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.showStickers

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.showTerrainCircle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "radius", 
      "terrainCircleSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.stopSwinging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.turretDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.updateDirt

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.updateTracksScroll

- Kind: method
- Signature: (self, leftScroll, rightScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftScroll", 
      "rightScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.updateTurretVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsSteering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

### vehicle_systems.CompoundAppearance.CompoundHolder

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

### vehicle_systems.CompoundAppearance.CrashedTracksController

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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager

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

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager", 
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

### vehicle_systems.CompoundAppearance.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

### vehicle_systems.CompoundAppearance.DIRT_UPDATE_MIN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "compIdx", 
      "startPoint", 
      "endPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "collisionRes", 
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "spaceID", 
      "networkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partIndex", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleHitEffectCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisions", 
      "segLength"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoints", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.EffectSettings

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

### vehicle_systems.CompoundAppearance.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### vehicle_systems.CompoundAppearance.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.Highlighter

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

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

### vehicle_systems.CompoundAppearance.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

### vehicle_systems.CompoundAppearance.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

### vehicle_systems.CompoundAppearance.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

### vehicle_systems.CompoundAppearance.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter", 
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

### vehicle_systems.CompoundAppearance.HullAimingController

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

### vehicle_systems.CompoundAppearance.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController", 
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

### vehicle_systems.CompoundAppearance.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController", 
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

### vehicle_systems.CompoundAppearance.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController", 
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

### vehicle_systems.CompoundAppearance.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController", 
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

### vehicle_systems.CompoundAppearance.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### vehicle_systems.CompoundAppearance.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.CompoundAppearance.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.CompoundAppearance.PartsGameObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "getExistingGameObject", 
    "getPartGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.CompoundAppearance.PartsGameObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.PartsGameObjects.getExistingGameObject

- Kind: method
- Signature: (self, partName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.PartsGameObjects.getPartGameObject

- Kind: method
- Signature: (self, partName, spaceID, parentGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partName", 
      "spaceID", 
      "parentGO"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/CompoundAppearance.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.ReparentToRootOnHierarchyDestroy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.CompoundAppearance.ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.CompoundAppearance.SiegeEffectsController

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

### vehicle_systems.CompoundAppearance.SiegeEffectsController._SiegeEffectsController__shake

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController", 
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

### vehicle_systems.CompoundAppearance.SiegeEffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController", 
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

### vehicle_systems.CompoundAppearance.SiegeEffectsController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController", 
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

### vehicle_systems.CompoundAppearance.SiegeEffectsController.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController", 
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

### vehicle_systems.CompoundAppearance.SpecialKeyPointNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "END", 
    "START", 
    "STATIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.CompoundAppearance.TankNodeNames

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

### vehicle_systems.CompoundAppearance.TankPartIndexes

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

### vehicle_systems.CompoundAppearance.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TankPartIndexes", 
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

### vehicle_systems.CompoundAppearance.TankSoundObjectsIndexes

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

### vehicle_systems.CompoundAppearance.TerrainCircleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "_TerrainCircleComponent__attachAreaVisualToModel", 
    "_TerrainCircleComponent__create", 
    "_TerrainCircleComponent__detachAreaVisualFromModel", 
    "_TerrainCircleComponent__getUpdateInterval", 
    "_TerrainCircleComponent__removeMotor", 
    "_TerrainCircleComponent__setMotor", 
    "_TerrainCircleComponent__update", 
    "attach", 
    "configure", 
    "destroy", 
    "detach", 
    "isAttached", 
    "isVisible", 
    "setVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__removeMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__setMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.attach

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.configure

- Kind: method
- Signature: (self, radius, terrainCircleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "radius", 
      "terrainCircleSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.isAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.setVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UpdateDirtContext(gameTime, appearanceComponent, lodCalculator, dirtComponent, waterSensor)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "dirtComponent", 
    "gameTime", 
    "lodCalculator", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext", 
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

### vehicle_systems.CompoundAppearance.UpdateDirtContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UpdateDirtContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext", 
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

### vehicle_systems.CompoundAppearance.UpdateDirtContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UpdateDirtContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext", 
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

### vehicle_systems.CompoundAppearance.UpdateDirtContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext"
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext"
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext"
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext"
}

### vehicle_systems.CompoundAppearance.UpdateDirtContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.UpdateDirtContext"
}

### vehicle_systems.CompoundAppearance.VehicleAppearanceComponent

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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple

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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple", 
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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple", 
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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple", 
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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

### vehicle_systems.CompoundAppearance.VehicleShadowManager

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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager", 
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

### vehicle_systems.CompoundAppearance._ActivationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATED", 
    "DEACTIVATED", 
    "MODEL_UPDATED", 
    "MODEL_UPDATING", 
    "NOT_ACTIVATED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicle_systems.CompoundAppearance._CAMOUFLAGE_MIN_INTENSITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.CompoundAppearance._DIRT_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.CompoundAppearance._GUN_RECOIL_NODE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.CompoundAppearance._MIN_DEPTH_FOR_HEAVY_SPLASH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.CompoundAppearance._MOVE_THROUGH_WATER_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.CompoundAppearance._PostmortemContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PostmortemContext(collisionObstaclesCollector, tessellationCollisionSensor)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "collisionObstaclesCollector", 
    "tessellationCollisionSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.CompoundAppearance._PostmortemContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext", 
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

### vehicle_systems.CompoundAppearance._PostmortemContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PostmortemContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext", 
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

### vehicle_systems.CompoundAppearance._PostmortemContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PostmortemContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext", 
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

### vehicle_systems.CompoundAppearance._PostmortemContext.collisionObstaclesCollector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

### vehicle_systems.CompoundAppearance._PostmortemContext.tessellationCollisionSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

### vehicle_systems.CompoundAppearance._ROOT_NODE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.CompoundAppearance._logger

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

### vehicle_systems.CompoundAppearance.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.loadingPriority

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.CompoundAppearance.partial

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

### vehicle_systems.CompoundAppearance.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### vehicle_systems.CompoundAppearance.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.CompoundAppearance.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.CompoundAppearance.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

### vehicle_systems.CompoundAppearance.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

### vehicle_systems.CompoundAppearance.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

### vehicle_systems.CompoundAppearance.removeComposition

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

### vehicle_systems.CompoundAppearance.tan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tan(x)

Return the tangent of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tan(x)\n\nReturn the tangent of x (measured in radians).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.CompoundAppearance.AppearanceDeactivatedEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__animatorCallback (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._calcWeaponEnergy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._connectCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._createStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._destroyStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._destroySystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._detachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectCompositionItems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectSlotName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._getTrackPairIndicesToDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initDrivetrain (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initEngineAudition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initLodLinks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initWheelsLinks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._onRequestModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._setFashions (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._setOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._setupModels (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._setupTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._stopEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._stopSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._updateAttachments (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance._updateCurrTerrainMatKinds (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.actualize (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.changeEngineMode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.changeSiegeState (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.computeVehicleHeight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.construct (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.createVehicleComposition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.getCurrentModelsSet (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.getTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.getVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.isIgnoreEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.isReady (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.multiGunRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onComponentsCreate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffectWithStopCallback (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.prerequisites (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.recoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.resetSwingingAnimator (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setCompositionReady (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setGunRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setIgnoreEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setSwingingAnimator (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setUseEngStartControlIdle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CommonTankAppearance.update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.attachments (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.boundEffects (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.collisions (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.compoundModel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.crashedTracksController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.customEffectManager (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.damageState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedEngineState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedGunState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.engineAudition (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.fashion (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.fashions (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.filter (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.flyingInfoProvider (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.frictionAudition (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.gearbox (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.gunAnimators (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.gunRecoil (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.hullAimingController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.id (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isAlive (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isComponentsCreated (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isCompositionReady (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isConstructed (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isCrewActive (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isDestroyed (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isInWater (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isLeftSideFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isObserver (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isRightSideFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isTurretDetached (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.isUnderwater (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.leveredSuspension (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.modelsSetParams (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.outfit (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.renderMode (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.slotPrefabs (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.splineTracks (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.state (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.suspension (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.suspensionSound (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.swingingAnimator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.terrainEffectMaterialNames (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.trackScrollController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.tracks (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.transmissionSlip (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.typeDescriptor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.vRespawnID (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.vStrCD (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleStickers (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleTraces (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.waterHeight (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.waterSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.weaponEnergy (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsAnimator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__activateOnModelUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__applyVehicleOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__arenaPeriodChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__attachTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__createTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__destroyEngineAudition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__linkCompound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onCrewKilled (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__processPostmortemComponents (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__reparentEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__requestModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__setTurbochargerSound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateClanSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateInsigniaSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateTransmissionScroll (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__vehicleUpdated (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._mtvm_original_prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.addCameraCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.addDamageSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.addSimulatedCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.addTempGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.changeDrawPassVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.changeVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.construct (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.deviceStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.disableCustomEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.getBounds (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.hideTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onChassisDestroySound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onEngineDamageRisk (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onFriction (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onVehicleHealthChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.removeCameraCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.removeDamageSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObjectIfExists (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.showAmmoBayEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.showStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.showTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.stopSwinging (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.updateDirt (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.updateTracksScroll (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CompoundAppearance.updateTurretVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance.highlighter (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance.isTerrainCircleVisible (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance — INHERITS → vehicle_appearance.common_tank_appearance.CommonTankAppearance (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CompoundHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.CustomEffectManager.update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — DECLARES_METHOD → vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.EffectSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.Event — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Event.clear (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.highlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_METHOD → vehicle_systems.CompoundAppearance.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.Highlighter.isOn (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.Highlighter.status (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.HullAimingController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.PartsGameObjects — DECLARES_METHOD → vehicle_systems.CompoundAppearance.PartsGameObjects.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects — DECLARES_METHOD → vehicle_systems.CompoundAppearance.PartsGameObjects.getExistingGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects — DECLARES_METHOD → vehicle_systems.CompoundAppearance.PartsGameObjects.getPartGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.ReparentToRootOnHierarchyDestroy — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.CompoundAppearance.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.SpecialKeyPointNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TankPartIndexes — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__create (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__removeMotor (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__setMotor (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.attach (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.configure (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.detach (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.isAttached (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.isVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.CompoundAppearance.TerrainCircleComponent.setVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance.UpdateDirtContext._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance.UpdateDirtContext._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance.UpdateDirtContext._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.UpdateDirtContext.appearanceComponent (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.UpdateDirtContext.dirtComponent (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.UpdateDirtContext.gameTime (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.UpdateDirtContext.lodCalculator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.UpdateDirtContext.waterSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.CompoundAppearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance._ActivationState — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicle_systems.CompoundAppearance._PostmortemContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance._PostmortemContext._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance._PostmortemContext._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext — DECLARES_METHOD → vehicle_systems.CompoundAppearance._PostmortemContext._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance._PostmortemContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_systems.CompoundAppearance._PostmortemContext — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance._PostmortemContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance._PostmortemContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.range — DECLARES_METHOD → vehicle_systems.CompoundAppearance.range._newrange__getitem_slice (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range — DECLARES_METHOD → vehicle_systems.CompoundAppearance.range.count (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range — DECLARES_METHOD → vehicle_systems.CompoundAppearance.range.index (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.range.start (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.range.step (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range — DECLARES_PROPERTY → vehicle_systems.CompoundAppearance.range.stop (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.CompoundAppearance — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.CompoundAppearance — IMPORTS → BattleReplay (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → Compound (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → SoundGroups (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → constants (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → items (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → math (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → typing (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → vehicle_systems.camouflages (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → vehicle_systems.components.engine_state (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance — IMPORTS → vehicle_systems.model_assembler (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:23Z | runtime_introspection | Read-only REPL inventory: 398 symbols and 400 relationships.
