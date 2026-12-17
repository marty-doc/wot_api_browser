# SimulatedVehicle runtime API

- Module: SimulatedVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:20Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### SimulatedVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### SimulatedVehicle.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder", 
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

### SimulatedVehicle.Event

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

### SimulatedVehicle.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.Event", 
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

### SimulatedVehicle.IAppearanceCache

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

### SimulatedVehicle.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.IAppearanceCache", 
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

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__decodeAndAddSticker

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__showDamageStickers

- Kind: method
- Signature: (self, stickers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stickers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle._createAppearance

- Kind: method
- Signature: (self, entityID, forceReloading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityID", 
      "forceReloading"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.getDynAttachments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.getMaxComponentIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipWheels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.getSimulatedSteeringDataLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.gunFireMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationIndex", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.gunOriginMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationIndex", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.showKillingSticker

- Kind: method
- Signature: (self, shellCompactDescr, isArmorPierced, hitPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellCompactDescr", 
      "isArmorPierced", 
      "hitPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.SimulatedVehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "SimulatedVehicle.SimulatedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trackStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.TankPartIndexes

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

### SimulatedVehicle.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.TankPartIndexes", 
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

### SimulatedVehicle.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "SimulatedVehicle.VEHICLE_HIT_EFFECT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.VEHICLE_SIEGE_STATE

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

### SimulatedVehicle.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE", 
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

### SimulatedVehicle.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE", 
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

### SimulatedVehicle.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE", 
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

### SimulatedVehicle.VehicleAppearanceCacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo", 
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

### SimulatedVehicle.VehicleAppearanceCacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo", 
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

### SimulatedVehicle.VehicleAppearanceCacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo", 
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
  "attribute_count": 14, 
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
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.VehicleBase.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.VehicleBase.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.VehicleBase.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "SimulatedVehicle.VehicleBase", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 4, 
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
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle._SimulatedVehicleSpeedProvider.set

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SimulatedVehicle.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.createWheelFilters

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
    "filename": "scripts/client_common/shared_utils/vehicle_utils.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.isAutoShootGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimulatedVehicle.partial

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

### SimulatedVehicle.setDamageSticker

- Kind: function
- Signature: (sticker, effectsIndex, prefabEffIndex, isPierced)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sticker", 
      "effectsIndex", 
      "prefabEffIndex", 
      "isPierced"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 484, 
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

- 2026-12-17T13:12:20Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 103 relationships.
