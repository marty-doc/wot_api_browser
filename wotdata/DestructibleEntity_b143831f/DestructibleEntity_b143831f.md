# DestructibleEntity runtime API

- Module: DestructibleEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:01Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### DestructibleEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "DamageFromShotDecoder", 
    "DestructibleEntity", 
    "DestructibleEntityState", 
    "DestructibleStickers", 
    "Math", 
    "SegmentCollisionResultExt", 
    "VEHICLE_HIT_EFFECT", 
    "_FET", 
    "_logger", 
    "absolute_import", 
    "destructible_entities", 
    "logging", 
    "nextTick", 
    "viewitems", 
    "viewvalues"
  ]
}

### DestructibleEntity.DamageFromShotDecoder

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

### DestructibleEntity.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder", 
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

### DestructibleEntity.DestructibleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_DestructibleEntity__checkStateTriggers", 
    "_DestructibleEntity__setDamageStickers", 
    "_DestructibleEntity__setDamageStickersDelayed", 
    "_DestructibleEntity__setPickingEnabled", 
    "_DestructibleEntity__updateState", 
    "collideSegmentExt", 
    "drawEdge", 
    "getGuiNode", 
    "getMatinfo", 
    "getStateBounds", 
    "isAlive", 
    "isDestroyed", 
    "isDestructibleComponent", 
    "isPlayerTeam", 
    "onEnterWorld", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "prerequisites", 
    "removeEdge", 
    "set_damageStickers", 
    "set_health", 
    "set_isActive", 
    "showDamageFromExplosion", 
    "showDamageFromShot"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### DestructibleEntity.DestructibleEntity._DestructibleEntity__checkStateTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setPickingEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity._DestructibleEntity__updateState

- Kind: method
- Signature: (self, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.getGuiNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.getStateBounds

- Kind: method
- Signature: (self, stateName, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateName", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.isDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.isDestructibleComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

### DestructibleEntity.DestructibleEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.onHealthChanged

- Kind: method
- Signature: (self, newHealth, attackerID, attackReasonID, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "newHealth", 
      "attackerID", 
      "attackReasonID", 
      "hitFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.set_health

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.set_isActive

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, damage, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "attackerID", 
      "damage", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntity.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitEffectCode, damage, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitEffectCode", 
      "damage", 
      "gunInstallationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntity.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DestructibleEntityStateComponent", 
    "_DestructibleEntityState__playEffect", 
    "_DestructibleEntityState__stopEffect", 
    "activate", 
    "collideAllWorld", 
    "damageStickers", 
    "deactivate", 
    "destroy", 
    "guiNode", 
    "isDestructibleComponent", 
    "isTriggered", 
    "name", 
    "onActivate", 
    "onResourcesLoaded", 
    "prereqs", 
    "reduceSegmentLength", 
    "setParent"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

### DestructibleEntity.DestructibleEntityState._DestructibleEntityState__playEffect

- Kind: method
- Signature: (self, effectName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectName", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState._DestructibleEntityState__stopEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.activate

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.collideAllWorld

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.damageStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

### DestructibleEntity.DestructibleEntityState.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.guiNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

### DestructibleEntity.DestructibleEntityState.isDestructibleComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.isTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

### DestructibleEntity.DestructibleEntityState.onActivate

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.onResourcesLoaded

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.prereqs

- Kind: method
- Signature: (self, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.reduceSegmentLength

- Kind: method
- Signature: (self, hitCompIndx, segStart, segEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hitCompIndx", 
      "segStart", 
      "segEnd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleEntityState.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleEntityState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DestructibleStickers__LOD_DISTANCE", 
    "_DestructibleStickers__addLegacyDamageSticker", 
    "_DestructibleStickers__addParametrizedDamageSticker", 
    "_DestructibleStickers__delLegacyDamageSticker", 
    "addDamageSticker", 
    "delDamageSticker", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleEntity.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "stickerID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Kind: method
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "prefabEffIndex", 
      "hitType", 
      "data", 
      "collisionComponent", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Kind: method
- Signature: (self, damageSticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "damageSticker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "stickerID", 
      "prefabEffIndex", 
      "data", 
      "collisionComponent", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.DestructibleStickers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.DestructibleStickers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleStickers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.SegmentCollisionResultExt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### DestructibleEntity.SegmentCollisionResultExt._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt", 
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

### DestructibleEntity.SegmentCollisionResultExt._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SegmentCollisionResultExt object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt", 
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

### DestructibleEntity.SegmentCollisionResultExt._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SegmentCollisionResultExt object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt", 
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

### DestructibleEntity.SegmentCollisionResultExt.compName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

### DestructibleEntity.SegmentCollisionResultExt.dist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

### DestructibleEntity.SegmentCollisionResultExt.hitAngleCos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

### DestructibleEntity.SegmentCollisionResultExt.matInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

### DestructibleEntity.VEHICLE_HIT_EFFECT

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

### DestructibleEntity.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntity.VEHICLE_HIT_EFFECT", 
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

### DestructibleEntity._FET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleEntity._logger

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

### DestructibleEntity.nextTick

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
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntity.viewitems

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

### DestructibleEntity.viewvalues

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

- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — DECLARES_METHOD → DestructibleEntity.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState._DestructibleEntityState__playEffect (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState._DestructibleEntityState__stopEffect (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.activate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.collideAllWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.deactivate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.destroy (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.isTriggered (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.onActivate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.onResourcesLoaded (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.prereqs (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.reduceSegmentLength (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_METHOD → DestructibleEntity.DestructibleEntityState.setParent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntity.DestructibleEntityState.damageStickers (Runtime property descriptor)
- DestructibleEntity.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntity.DestructibleEntityState.guiNode (Runtime property descriptor)
- DestructibleEntity.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntity.DestructibleEntityState.name (Runtime property descriptor)
- DestructibleEntity.DestructibleEntityState — INHERITS → cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity._DestructibleEntity__checkStateTriggers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity._DestructibleEntity__setPickingEnabled (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity._DestructibleEntity__updateState (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.collideSegmentExt (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.drawEdge (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.getGuiNode (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.getMatinfo (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.getStateBounds (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.isAlive (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.isDestroyed (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.onEnterWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.onHealthChanged (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.onLeaveWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.prerequisites (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.removeEdge (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.set_damageStickers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.set_health (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.set_isActive (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.showDamageFromExplosion (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_METHOD → DestructibleEntity.DestructibleEntity.showDamageFromShot (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity — DECLARES_PROPERTY → DestructibleEntity.DestructibleEntity.isPlayerTeam (Runtime property descriptor)
- DestructibleEntity.DestructibleEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — DECLARES_METHOD → DestructibleEntity.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_METHOD → DestructibleEntity.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_METHOD → DestructibleEntity.SegmentCollisionResultExt._make (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_METHOD → DestructibleEntity.SegmentCollisionResultExt._replace (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_PROPERTY → DestructibleEntity.SegmentCollisionResultExt.compName (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_PROPERTY → DestructibleEntity.SegmentCollisionResultExt.dist (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_PROPERTY → DestructibleEntity.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt — DECLARES_PROPERTY → DestructibleEntity.SegmentCollisionResultExt.matInfo (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt — INHERITS → __builtin__.tuple (Runtime class __bases__)
- DestructibleEntity.VEHICLE_HIT_EFFECT — DECLARES_METHOD → DestructibleEntity.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DestructibleEntity._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntity — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- DestructibleEntity — IMPORTS → BigWorld (Runtime module namespace reference)
- DestructibleEntity — IMPORTS → Math (Runtime module namespace reference)
- DestructibleEntity — IMPORTS → destructible_entities (Runtime module namespace reference)
- DestructibleEntity — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:01Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 76 relationships.
