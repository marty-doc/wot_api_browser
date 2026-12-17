# DetachedTurret runtime API

- Module: DetachedTurret
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:02Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### DetachedTurret

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ArmorHitPlacement", 
    "BigWorld", 
    "CGF", 
    "ColliderTypes", 
    "DamageFromShotDecoder", 
    "DetachedTurret", 
    "DetachedTurretSystem", 
    "EffectsListPlayer", 
    "GenericComponents", 
    "LOG_DEBUG", 
    "Math", 
    "ModelBoundEffects", 
    "ModelStates", 
    "ModelsSetParams", 
    "SERVER_TICK_LENGTH", 
    "SoftException", 
    "SoundStartParam", 
    "SpecialKeyPointNames", 
    "SynchronousDetachment", 
    "TankNodeNames", 
    "TankPartNames", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleEnterTimer", 
    "VehicleStickers", 
    "_HitEffects", 
    "_MIN_COLLISION_SPEED", 
    "_TurretDetachmentEffects", 
    "_logger", 
    "absolute_import", 
    "calcSurfaceMaterialNearPoint", 
    "division", 
    "game_events", 
    "getPartModelsFromDesc", 
    "logging", 
    "material_kinds", 
    "math_utils", 
    "prepareBattleOutfit", 
    "resolveShotPrefabEffect", 
    "typing", 
    "vehicle_composition", 
    "vehicles"
  ]
}

### DetachedTurret.ArmorHitPlacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  WHEEL

  REGULAR

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "REGULAR", 
    "WHEEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DetachedTurret.ArmorHitPlacement.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ArmorHitPlacement"
}

### DetachedTurret.ColliderTypes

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

### DetachedTurret.DamageFromShotDecoder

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

### DetachedTurret.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DamageFromShotDecoder", 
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

### DetachedTurret.DetachedTurret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_DetachedTurret__checkIsBeingPulled", 
    "_DetachedTurret__createAndAttachStickers", 
    "_DetachedTurret__getModels", 
    "_DetachedTurret__prepareModelAssembler", 
    "allTurrets", 
    "changeAppearanceVisibility", 
    "drawEdge", 
    "hide", 
    "isAlive", 
    "onActivated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onStaticCollision", 
    "playDetachmentEffects", 
    "prerequisites", 
    "reload", 
    "removeEdge", 
    "set_isCollidingWithWorld", 
    "set_isUnderWater", 
    "show", 
    "showDamageFromShot", 
    "stopDetachmentEffects", 
    "update"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### DetachedTurret.DetachedTurret._DetachedTurret__checkIsBeingPulled

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret._DetachedTurret__createAndAttachStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret._DetachedTurret__getModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret._DetachedTurret__prepareModelAssembler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.changeAppearanceVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.drawEdge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.onActivated

- Kind: method
- Signature: (self, collisions, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collisions", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.playDetachmentEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "static"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.removeEdge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.set_isCollidingWithWorld

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.set_isUnderWater

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.showDamageFromShot

- Kind: method
- Signature: (self, points, effectsIndex, prefabEffectsIndex, shellVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "points", 
      "effectsIndex", 
      "prefabEffectsIndex", 
      "shellVelocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.stopDetachmentEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "forceDelete", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurret.update

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurretSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DetachedTurretActivate", 
    "DetachedTurretIterate", 
    "Reactions", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### DetachedTurret.DetachedTurretSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurretSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.DetachedTurretSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.DetachedTurretSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

### DetachedTurret.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

### DetachedTurret.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForNextKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "startKeyPoint", 
      "callbackFunc", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keepPosteffects", 
      "forceCallback", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DetachedTurret.ModelBoundEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNew", 
    "addNewToNode", 
    "destroy", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DetachedTurret.ModelBoundEffects.addNew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelBoundEffects", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "matProv", 
      "effectsList", 
      "keyPoints", 
      "waitForKeyOff"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### DetachedTurret.ModelBoundEffects.addNewToNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelBoundEffects", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "node", 
      "matProv", 
      "effectsList", 
      "keyPoints", 
      "waitForKeyOff", 
      "excludeTags"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### DetachedTurret.ModelBoundEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelBoundEffects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.ModelBoundEffects.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelBoundEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.ModelBoundEffects.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelBoundEffects", 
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
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.ModelStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DetachedTurret.ModelsSetParams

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

### DetachedTurret.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelsSetParams", 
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

### DetachedTurret.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelsSetParams", 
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

### DetachedTurret.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "DetachedTurret.ModelsSetParams", 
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

### DetachedTurret.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

### DetachedTurret.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

### DetachedTurret.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

### DetachedTurret.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DetachedTurret.SoftException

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

### DetachedTurret.SoundStartParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SoundStartParam(name, value)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### DetachedTurret.SoundStartParam._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SoundStartParam", 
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

### DetachedTurret.SoundStartParam._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SoundStartParam object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "DetachedTurret.SoundStartParam", 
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

### DetachedTurret.SoundStartParam._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SoundStartParam object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "DetachedTurret.SoundStartParam", 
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

### DetachedTurret.SoundStartParam.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.SoundStartParam"
}

### DetachedTurret.SoundStartParam.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.SoundStartParam"
}

### DetachedTurret.SpecialKeyPointNames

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

### DetachedTurret.SynchronousDetachment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SynchronousDetachment__updateVisibility", 
    "_canAcceptVehicle", 
    "_onCallbackTick", 
    "_onDirectTick", 
    "_onSearchProgress", 
    "_onTimedOutTick", 
    "needSynchronousDetachment", 
    "onEnterWorld", 
    "onInit", 
    "transferInputs"
  ], 
  "bases": [
    "DetachedTurret.VehicleEnterTimer"
  ]
}

### DetachedTurret.SynchronousDetachment._SynchronousDetachment__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment._canAcceptVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment._onCallbackTick

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment._onDirectTick

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment._onSearchProgress

- Kind: method
- Signature: (self, ratio)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratio"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment._onTimedOutTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment.needSynchronousDetachment

- Kind: method
- Signature: (turret)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "turret"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment.onEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment.onInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.SynchronousDetachment.transferInputs

- Kind: method
- Signature: (vehicle, turret)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.SynchronousDetachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "turret"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.TankNodeNames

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

### DetachedTurret.TankPartNames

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

### DetachedTurret.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.TankPartNames", 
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

### DetachedTurret.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.TankPartNames", 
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

### DetachedTurret.VEHICLE_HIT_EFFECT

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

### DetachedTurret.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VEHICLE_HIT_EFFECT", 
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

### DetachedTurret.VehicleEnterTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleEnterTimer__onCallback", 
    "_VehicleEnterTimer__startCallback", 
    "_canAcceptVehicle", 
    "_onCallbackTick", 
    "_onDirectTick", 
    "_onSearchProgress", 
    "_onTimedOutTick", 
    "cancel", 
    "getVehicle", 
    "isRunning", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__onCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__startCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._canAcceptVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._onCallbackTick

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._onDirectTick

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._onSearchProgress

- Kind: method
- Signature: (self, ratio)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratio"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer._onTimedOutTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleEnterTimer.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

### DetachedTurret.VehicleEnterTimer.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleEnterTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.VehicleStickers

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

### DetachedTurret.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__addDamageStickerGO

- Kind: method
- Signature: (code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Kind: method
- Signature: (code, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Kind: method
- Signature: (self, insigniaType, isDamaged, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__setAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._VehicleStickers__setShow

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._createComponentSlots

- Kind: method
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._createDebugStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._createGunSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._filterClanEmblems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._hasModelsSetClanSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers._mtvm_original_createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.alpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DetachedTurret.VehicleStickers"
}

### DetachedTurret.VehicleStickers.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.attachInsigniaReceiverStickers

- Kind: method
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.bindReceiver

- Kind: method
- Signature: (self, partIdx, receiverId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.getCurrentInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.getStickerPack

- Kind: method
- Signature: (self, packType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.processPendingDamageStickers

- Kind: method
- Signature: (self, collisionComponent, isCompositionReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.setClanID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.setInsigniaRank

- Kind: method
- Signature: (self, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret.VehicleStickers.show

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DetachedTurret.VehicleStickers"
}

### DetachedTurret.VehicleStickers.unbindReceiver

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret.VehicleStickers", 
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

### DetachedTurret._HitEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showHit"
  ], 
  "bases": [
    "helpers.bound_effects.ModelBoundEffects"
  ]
}

### DetachedTurret._HitEffects.showHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._HitEffects", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "shotPoint", 
      "effectsIndex", 
      "nodeName", 
      "excludeTags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._MIN_COLLISION_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DetachedTurret._TurretDetachmentEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "State", 
    "_DROP_ENERGY_PARAM", 
    "_MAX_COLLISION_ENERGY", 
    "_MIN_COLLISION_ENERGY", 
    "_MIN_NORMALIZED_ENERGY", 
    "_TurretDetachmentEffects__EFFECT_NAMES", 
    "_TurretDetachmentEffects__normalizeEnergy", 
    "_TurretDetachmentEffects__playPullEffect", 
    "_TurretDetachmentEffects__stopPullEffects", 
    "_TurretDetachmentEffects__stopStateEffects", 
    "destroy", 
    "notifyAboutBeingPulled", 
    "notifyAboutCollision", 
    "playStateEffect", 
    "stopEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__normalizeEnergy

- Kind: method
- Signature: (self, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__playPullEffect

- Kind: method
- Signature: (self, effectMaterialIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectMaterialIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopPullEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopStateEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects.notifyAboutBeingPulled

- Kind: method
- Signature: (self, isPulled, effectMaterialIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPulled", 
      "effectMaterialIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects.notifyAboutCollision

- Kind: method
- Signature: (self, energy, collisionPoint, effectMaterialIdx, groundEffect, underWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "energy", 
      "collisionPoint", 
      "effectMaterialIdx", 
      "groundEffect", 
      "underWater"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects.playStateEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startKeyPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "start"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._TurretDetachmentEffects.stopEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DetachedTurret._TurretDetachmentEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret._logger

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

### DetachedTurret.calcSurfaceMaterialNearPoint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "point", 
      "normal", 
      "spaceID", 
      "defaultEffectMaterial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ground"
    ], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.getPartModelsFromDesc

- Kind: function
- Signature: (vehicleDesc, modelsSetParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "modelsSetParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.prepareBattleOutfit

- Kind: function
- Signature: (outfitCD, vehicleDescriptor, vehicleId, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfitCD", 
      "vehicleDescriptor", 
      "vehicleId", 
      "isPlayerVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/camouflages.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DetachedTurret.resolveShotPrefabEffect

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefabEffIndex", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 73, 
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

- DetachedTurret.ArmorHitPlacement — DECLARES_PROPERTY → DetachedTurret.ArmorHitPlacement.name (Runtime property descriptor)
- DetachedTurret.ArmorHitPlacement — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DetachedTurret.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — DECLARES_METHOD → DetachedTurret.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.DetachedTurretSystem — DECLARES_METHOD → DetachedTurret.DetachedTurretSystem.commonUpdate (Runtime class dictionary)
- DetachedTurret.DetachedTurretSystem — DECLARES_METHOD → DetachedTurret.DetachedTurretSystem.periodUpdate (Runtime class dictionary)
- DetachedTurret.DetachedTurretSystem — INHERITS → CGF.System (Runtime class __bases__)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret._DetachedTurret__checkIsBeingPulled (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret._DetachedTurret__createAndAttachStickers (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret._DetachedTurret__getModels (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret._DetachedTurret__prepareModelAssembler (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.changeAppearanceVisibility (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.drawEdge (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.hide (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.isAlive (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.onActivated (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.onEnterWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.onLeaveWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.onStaticCollision (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.playDetachmentEffects (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.prerequisites (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.reload (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.removeEdge (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.set_isCollidingWithWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.set_isUnderWater (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.show (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.showDamageFromShot (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.stopDetachmentEffects (Runtime class dictionary)
- DetachedTurret.DetachedTurret — DECLARES_METHOD → DetachedTurret.DetachedTurret.update (Runtime class dictionary)
- DetachedTurret.DetachedTurret — INHERITS → BigWorld.Entity (Runtime class __bases__)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer.clear (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer.keyOff (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer.play (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer.reattachTo (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_METHOD → DetachedTurret.EffectsListPlayer.stop (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer — DECLARES_PROPERTY → DetachedTurret.EffectsListPlayer.effectsList (Runtime property descriptor)
- DetachedTurret.EffectsListPlayer — DECLARES_PROPERTY → DetachedTurret.EffectsListPlayer.isPlaying (Runtime property descriptor)
- DetachedTurret.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.ModelBoundEffects — DECLARES_METHOD → DetachedTurret.ModelBoundEffects.addNew (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects — DECLARES_METHOD → DetachedTurret.ModelBoundEffects.addNewToNode (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects — DECLARES_METHOD → DetachedTurret.ModelBoundEffects.destroy (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects — DECLARES_METHOD → DetachedTurret.ModelBoundEffects.reattachTo (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects — DECLARES_METHOD → DetachedTurret.ModelBoundEffects.stop (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.ModelsSetParams — DECLARES_METHOD → DetachedTurret.ModelsSetParams._asdict (Runtime class dictionary)
- DetachedTurret.ModelsSetParams — DECLARES_METHOD → DetachedTurret.ModelsSetParams._make (Runtime class dictionary)
- DetachedTurret.ModelsSetParams — DECLARES_METHOD → DetachedTurret.ModelsSetParams._replace (Runtime class dictionary)
- DetachedTurret.ModelsSetParams — DECLARES_PROPERTY → DetachedTurret.ModelsSetParams.attachments (Runtime property descriptor)
- DetachedTurret.ModelsSetParams — DECLARES_PROPERTY → DetachedTurret.ModelsSetParams.skin (Runtime property descriptor)
- DetachedTurret.ModelsSetParams — DECLARES_PROPERTY → DetachedTurret.ModelsSetParams.state (Runtime property descriptor)
- DetachedTurret.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- DetachedTurret.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- DetachedTurret.SoundStartParam — DECLARES_METHOD → DetachedTurret.SoundStartParam._asdict (Runtime class dictionary)
- DetachedTurret.SoundStartParam — DECLARES_METHOD → DetachedTurret.SoundStartParam._make (Runtime class dictionary)
- DetachedTurret.SoundStartParam — DECLARES_METHOD → DetachedTurret.SoundStartParam._replace (Runtime class dictionary)
- DetachedTurret.SoundStartParam — DECLARES_PROPERTY → DetachedTurret.SoundStartParam.name (Runtime property descriptor)
- DetachedTurret.SoundStartParam — DECLARES_PROPERTY → DetachedTurret.SoundStartParam.value (Runtime property descriptor)
- DetachedTurret.SoundStartParam — INHERITS → __builtin__.tuple (Runtime class __bases__)
- DetachedTurret.SpecialKeyPointNames — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._SynchronousDetachment__updateVisibility (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._canAcceptVehicle (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._onCallbackTick (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._onDirectTick (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._onSearchProgress (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment._onTimedOutTick (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment.needSynchronousDetachment (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment.onEnterWorld (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment.onInit (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — DECLARES_METHOD → DetachedTurret.SynchronousDetachment.transferInputs (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment — INHERITS → DetachedTurret.VehicleEnterTimer (Runtime class __bases__)
- DetachedTurret.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.TankPartNames — DECLARES_METHOD → DetachedTurret.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- DetachedTurret.TankPartNames — DECLARES_METHOD → DetachedTurret.TankPartNames.getIdx (Runtime class dictionary)
- DetachedTurret.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.VEHICLE_HIT_EFFECT — DECLARES_METHOD → DetachedTurret.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__onCallback (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__startCallback (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._canAcceptVehicle (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._onCallbackTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._onDirectTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._onSearchProgress (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer._onTimedOutTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer.cancel (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer.getVehicle (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_METHOD → DetachedTurret.VehicleEnterTimer.start (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer — DECLARES_PROPERTY → DetachedTurret.VehicleEnterTimer.isRunning (Runtime property descriptor)
- DetachedTurret.VehicleEnterTimer — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._createComponentSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._createGunSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._createStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.addDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.attach (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.bindReceiver (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.delDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.detach (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.getStickerPack (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.setClanID (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_METHOD → DetachedTurret.VehicleStickers.unbindReceiver (Runtime class dictionary)
- DetachedTurret.VehicleStickers — DECLARES_PROPERTY → DetachedTurret.VehicleStickers.alpha (Runtime property descriptor)
- DetachedTurret.VehicleStickers — DECLARES_PROPERTY → DetachedTurret.VehicleStickers.show (Runtime property descriptor)
- DetachedTurret.VehicleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret._HitEffects — DECLARES_METHOD → DetachedTurret._HitEffects.showHit (Runtime class dictionary)
- DetachedTurret._HitEffects — INHERITS → helpers.bound_effects.ModelBoundEffects (Runtime class __bases__)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__normalizeEnergy (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__playPullEffect (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopPullEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopStateEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects.destroy (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects.notifyAboutBeingPulled (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects.notifyAboutCollision (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects.playStateEffect (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — DECLARES_METHOD → DetachedTurret._TurretDetachmentEffects.stopEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- DetachedTurret — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- DetachedTurret — IMPORTS → BigWorld (Runtime module namespace reference)
- DetachedTurret — IMPORTS → CGF (Runtime module namespace reference)
- DetachedTurret — IMPORTS → GenericComponents (Runtime module namespace reference)
- DetachedTurret — IMPORTS → Math (Runtime module namespace reference)
- DetachedTurret — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)
- DetachedTurret — IMPORTS → items.vehicles (Runtime module namespace reference)
- DetachedTurret — IMPORTS → logging (Runtime module namespace reference)
- DetachedTurret — IMPORTS → material_kinds (Runtime module namespace reference)
- DetachedTurret — IMPORTS → math_utils (Runtime module namespace reference)
- DetachedTurret — IMPORTS → typing (Runtime module namespace reference)
- DetachedTurret — IMPORTS → vehicle_systems.vehicle_composition (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:02Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 157 relationships.
