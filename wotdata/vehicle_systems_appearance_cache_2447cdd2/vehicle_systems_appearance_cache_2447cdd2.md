# vehicle_systems.appearance_cache runtime API

- Module: vehicle_systems.appearance_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:15Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### vehicle_systems.appearance_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 17, 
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
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "onFinishedCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "info", 
      "onLoadedCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__makeUniqueKey

- Kind: method
- Signature: (vehID, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehID", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onAppearanceLoaded

- Kind: method
- Signature: (self, key, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onResourceLoaded

- Kind: method
- Signature: (self, compactDescr, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateAppearanceCache

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateResourceCache

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.AppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.CompoundAppearance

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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__activateOnModelUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__applyVehicleOutfit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__arenaPeriodChanged

- Kind: method
- Signature: (self, period, *otherArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__attachTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__createTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__destroyEngineAudition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__linkCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onCrewKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onModelsRefresh

- Kind: method
- Signature: (self, modelState, resourceList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle

- Kind: method
- Signature: (self, vehicle, isTurretDetached, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__processPostmortemComponents

- Kind: method
- Signature: (self, postmrtCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__reparentEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__requestModelsRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__setTurbochargerSound

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateClanSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateInsigniaSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateTransmissionScroll

- Kind: method
- Signature: (self, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__vehicleUpdated

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._attachStickers

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._getWheelsFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._initDirtComponent

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._initiateRecoil

- Kind: method
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._mtvm_original_prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._onEngineStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._periodicUpdate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._prepareOutfit

- Kind: method
- Signature: (self, outfitCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance._startSystems

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.addDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.addSimulatedCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.addTempGameObject

- Kind: method
- Signature: (self, component, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.changeVisibility

- Kind: method
- Signature: (self, modelVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.construct

- Kind: method
- Signature: (self, isPlayer, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.delCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.deviceStateChanged

- Kind: method
- Signature: (self, deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.disableCustomEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.getWheelsSteeringMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.hideTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onChassisDestroySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onDeactivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onDestroy

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onEngineDamageRisk

- Kind: method
- Signature: (self, risk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onFriction

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onUnderWaterSwitch

- Kind: method
- Signature: (self, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onVehicleHealthChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.onWaterSplash

- Kind: method
- Signature: (self, waterHitPoint, isHeavySplash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.removeDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObject

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObjectIfExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicleInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.setupGunMatrixTargets

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.showStickers

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.showTerrainCircle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.stopSwinging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.turretDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.updateDirt

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.updateTracksScroll

- Kind: method
- Signature: (self, leftScroll, rightScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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

### vehicle_systems.appearance_cache.CompoundAppearance.updateTurretVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance", 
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
  "attribute_count": 6, 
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
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.appearance_cache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 7, 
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
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData", 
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

### vehicle_systems.appearance_cache._AssemblerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AssemblerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData", 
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

### vehicle_systems.appearance_cache._AssemblerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AssemblerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData", 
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
  "attribute_count": 5, 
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
  "owner_class": "vehicle_systems.appearance_cache._LoadInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/appearance_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### vehicle_systems.appearance_cache.namedtuple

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

### vehicle_systems.appearance_cache.viewvalues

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

- 2026-12-17T13:14:15Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 115 relationships.
