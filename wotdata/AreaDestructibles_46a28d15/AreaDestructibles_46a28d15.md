# AreaDestructibles runtime API

- Module: AreaDestructibles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:20Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### AreaDestructibles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "COLOR_RED", 
    "COLOR_WHITE", 
    "ClientDestructiblesCache", 
    "DESTRUCTIBLE_MATKIND", 
    "DestructiblesCache", 
    "DestructiblesManager", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "LaunchEffectArgs", 
    "Math", 
    "WWISE", 
    "_DestructiblesAnimator", 
    "_MAX_PITCH_TO_CHECK_TERRAIN", 
    "_SHOT_EXPLOSION_SYNC_TIMEOUT", 
    "_TREE_EFFECTS_SCALE_RATIO", 
    "_encodeModule", 
    "_extractEffectLists", 
    "_fallCollideCallback", 
    "_getOrCreateFashion", 
    "_getOrCreateStaticHavokFashion", 
    "_printErrDescNotAvailable", 
    "absolute_import", 
    "clear", 
    "division", 
    "g_cache", 
    "g_destructiblesAnimator", 
    "g_destructiblesManager", 
    "init", 
    "isPlayerAccount", 
    "listvalues", 
    "math", 
    "namedtuple", 
    "partial", 
    "pdc", 
    "perf_counter", 
    "physics_shared", 
    "random", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### AreaDestructibles.AreaDestructibles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AreaDestructibles__applyDestroyedFragiles", 
    "_AreaDestructibles__applyDestroyedModules", 
    "_AreaDestructibles__applyDestructibleDestroy", 
    "_AreaDestructibles__applyFallenColumns", 
    "_AreaDestructibles__applyFallenTrees", 
    "isDestructibleBroken", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "setPause", 
    "set_destroyedFragiles", 
    "set_destroyedModules", 
    "set_fallenColumns", 
    "set_fallenTrees"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedFragiles

- Kind: method
- Signature: (self, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedModules

- Kind: method
- Signature: (self, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestructibleDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenColumns

- Kind: method
- Signature: (self, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenTrees

- Kind: method
- Signature: (self, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles.isDestructibleBroken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemIndex", 
      "matKind", 
      "destrType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles.setPause

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.AreaDestructibles.set_destroyedFragiles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AreaDestructibles.AreaDestructibles.set_destroyedModules

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AreaDestructibles.AreaDestructibles.set_fallenColumns

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AreaDestructibles.AreaDestructibles.set_fallenTrees

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.AreaDestructibles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_destruction/mod_m_destruction_markers.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AreaDestructibles.ClientDestructiblesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDestructibleDesc"
  ], 
  "bases": [
    "DestructiblesCache.DestructiblesCache"
  ]
}

### AreaDestructibles.ClientDestructiblesCache.getDestructibleDesc

- Kind: method
- Signature: (self, spaceID, chunkID, destrIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.ClientDestructiblesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "destrIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DESTRUCTIBLE_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

### AreaDestructibles.DestructiblesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_DestructiblesManager__delayedHavokExplosion", 
    "_DestructiblesManager__destroyDestructible", 
    "_DestructiblesManager__destroyFragile", 
    "_DestructiblesManager__destroyModule", 
    "_DestructiblesManager__dropDestructible", 
    "_DestructiblesManager__getDestrInitialMatrix", 
    "_DestructiblesManager__getEffectParams", 
    "_DestructiblesManager__launchEffect", 
    "_DestructiblesManager__launchFallEffect", 
    "_DestructiblesManager__launchTreeFallEffect", 
    "_DestructiblesManager__logErrorTooMuchDestructibles", 
    "_DestructiblesManager__onResourceLoad", 
    "_DestructiblesManager__pickPrefferedTiltAngle", 
    "_DestructiblesManager__playModuleDestructionAnimation", 
    "_DestructiblesManager__reduceExplosionCacheByTimeout", 
    "_DestructiblesManager__setFragileDestroyed", 
    "_DestructiblesManager__setModuleDestroyed", 
    "_DestructiblesManager__startLifetimeEffect", 
    "_DestructiblesManager__stopLifetimeEffect", 
    "_DestructiblesManager__touchDown", 
    "_DestructiblesManager__touchDownWithEffect", 
    "_addController", 
    "_delController", 
    "clear", 
    "getController", 
    "getSpaceID", 
    "isChunkLoaded", 
    "onAfterReplayTimeWarp", 
    "onBeforeReplayTimeWarp", 
    "onChunkLoad", 
    "onChunkLoose", 
    "onPlayModuleDestructionAnimation", 
    "onProjectileExploded", 
    "orderDestructibleDestroy", 
    "setPause", 
    "startSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__delayedHavokExplosion

- Kind: method
- Signature: (self, spaceID, explosionInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "explosionInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyDestructible

- Kind: method
- Signature: (self, chunkID, dmgType, destData, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chunkID", 
      "dmgType", 
      "destData", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyFragile

- Kind: method
- Signature: (self, chunkID, destrIndex, isNeedAnimation, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "isNeedAnimation", 
      "isShotDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyModule

- Kind: method
- Signature: (self, chunkID, destrIndex, matKind, isNeedAnimation, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "matKind", 
      "isNeedAnimation", 
      "isShotDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__dropDestructible

- Kind: method
- Signature: (self, chunkID, destrIndex, dmgType, fallDirYaw, pitchConstr, fallSpeed, isAnimate, obstacleCollisionFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "dmgType", 
      "fallDirYaw", 
      "pitchConstr", 
      "fallSpeed", 
      "isAnimate", 
      "obstacleCollisionFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__getDestrInitialMatrix

- Kind: method
- Signature: (self, chunkID, destrIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__getEffectParams

- Kind: method
- Signature: (self, lArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lArgs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "callbackOnStop"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchFallEffect

- Kind: method
- Signature: (self, chunkID, destrIndex, effectType, fallDirYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "effectType", 
      "fallDirYaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchTreeFallEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "effectType", 
      "fallDirYaw", 
      "tintColor"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__logErrorTooMuchDestructibles

- Kind: method
- Signature: (self, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__onResourceLoad

- Kind: method
- Signature: (self, spaceID, chunkID, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__pickPrefferedTiltAngle

- Kind: method
- Signature: (self, chunkID, destrIndex, hitDirYaw, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "hitDirYaw", 
      "desc"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__playModuleDestructionAnimation

- Kind: method
- Signature: (self, effectArgs, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectArgs", 
      "isShotDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__reduceExplosionCacheByTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__setFragileDestroyed

- Kind: method
- Signature: (self, spaceID, chunkID, destrIndex, isNeedAnimation, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "destrIndex", 
      "isNeedAnimation", 
      "isShotDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__setModuleDestroyed

- Kind: method
- Signature: (self, spaceID, chunkID, destrIndex, moduleIndex, isNeedAnimation, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "destrIndex", 
      "moduleIndex", 
      "isNeedAnimation", 
      "isShotDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__startLifetimeEffect

- Kind: method
- Signature: (self, chunkID, destrIndex, moduleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "moduleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__stopLifetimeEffect

- Kind: method
- Signature: (self, chunkID, destrIndex, moduleKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "moduleKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDown

- Kind: method
- Signature: (self, chunkID, destrIndex, isNeedAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "isNeedAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDownWithEffect

- Kind: method
- Signature: (self, chunkID, destrIndex, fallDirYaw, touchEffect, breakEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "fallDirYaw", 
      "touchEffect", 
      "breakEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._addController

- Kind: method
- Signature: (self, chunkID, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chunkID", 
      "ctrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager._delController

- Kind: method
- Signature: (self, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.getController

- Kind: method
- Signature: (self, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.isChunkLoaded

- Kind: method
- Signature: (self, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onAfterReplayTimeWarp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onBeforeReplayTimeWarp

- Kind: method
- Signature: (self, rewind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onChunkLoad

- Kind: method
- Signature: (self, chunkID, numDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chunkID", 
      "numDestructibles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onChunkLoose

- Kind: method
- Signature: (self, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onPlayModuleDestructionAnimation

- Kind: method
- Signature: (self, chunkID, destrIndex, moduleIndex, isShotDamage, isHavokSpawnedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "chunkID", 
      "destrIndex", 
      "moduleIndex", 
      "isShotDamage", 
      "isHavokSpawnedDestructibles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.onProjectileExploded

- Kind: method
- Signature: (self, hitParams, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitParams", 
      "damagedDestructibles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.orderDestructibleDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "dmgType", 
      "destrData", 
      "isNeedAnimation", 
      "syncWithProjectile", 
      "forceRemove"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.setPause

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.DestructiblesManager.startSpace

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.DestructiblesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AreaDestructibles.LOG_ERROR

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

### AreaDestructibles.LaunchEffectArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LaunchEffectArgs(chunkID, destrIndex, moduleIndex, destrType, effectType, effectCategory, effectName, isHavokSpawnedDestructibles, pos, dir, scale)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chunkID", 
    "destrIndex", 
    "destrType", 
    "dir", 
    "effectCategory", 
    "effectName", 
    "effectType", 
    "isHavokSpawnedDestructibles", 
    "moduleIndex", 
    "pos", 
    "scale"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AreaDestructibles.LaunchEffectArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles.LaunchEffectArgs", 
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

### AreaDestructibles.LaunchEffectArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LaunchEffectArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AreaDestructibles.LaunchEffectArgs", 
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

### AreaDestructibles.LaunchEffectArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LaunchEffectArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AreaDestructibles.LaunchEffectArgs", 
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

### AreaDestructibles.LaunchEffectArgs.chunkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.destrIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.destrType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.dir

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.effectCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.effectName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.effectType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.isHavokSpawnedDestructibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.moduleIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.pos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles.LaunchEffectArgs.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

### AreaDestructibles._DestructiblesAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_DestructiblesAnimator__FALL_ATOM", 
    "_DestructiblesAnimator__FALL_TREE", 
    "_DestructiblesAnimator__INIT_SPEED_NORMALISER", 
    "_DestructiblesAnimator__MAX_PHYS_UPDATE_DELAY", 
    "_DestructiblesAnimator__MAX_SIMULATION_DURATION", 
    "_DestructiblesAnimator__STOP_SIMULATION_EPSILON", 
    "_DestructiblesAnimator__UPDATE_INTERVAL", 
    "_DestructiblesAnimator__moveBody", 
    "_DestructiblesAnimator__positionBodyModel", 
    "_DestructiblesAnimator__startUpdate", 
    "_DestructiblesAnimator__stopUpdate", 
    "_DestructiblesAnimator__update", 
    "_DestructiblesAnimator__updateCallback", 
    "clear", 
    "showFall", 
    "showFallTree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__moveBody

- Kind: method
- Signature: (self, body, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "body", 
      "dt"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__positionBodyModel

- Kind: method
- Signature: (self, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "body"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__startUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__stopUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__update

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__updateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator.showFall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "destrIndex", 
      "fallDirYaw", 
      "pitchConstr", 
      "discreteInitSpeed", 
      "isNeedAnimation", 
      "initialMatrix", 
      "touchdownCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._DestructiblesAnimator.showFallTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaDestructibles._DestructiblesAnimator", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "spaceID", 
      "chunkID", 
      "destrIndex", 
      "fallDirYaw", 
      "pitchConstr", 
      "discreteInitSpeed", 
      "isNeedAnimation", 
      "initialMatrix", 
      "touchdownCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._MAX_PITCH_TO_CHECK_TERRAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AreaDestructibles._SHOT_EXPLOSION_SYNC_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AreaDestructibles._TREE_EFFECTS_SCALE_RATIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AreaDestructibles._encodeModule

- Kind: function
- Signature: (chunkID, structureIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "chunkID", 
      "structureIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._extractEffectLists

- Kind: function
- Signature: (desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "desc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._fallCollideCallback

- Kind: function
- Signature: (curItemIndex, curChunkID, matKind, collFlags, itemIndex, chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "curItemIndex", 
      "curChunkID", 
      "matKind", 
      "collFlags", 
      "itemIndex", 
      "chunkID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._getOrCreateFashion

- Kind: function
- Signature: (spaceID, chunkID, destrIndex, enableHavok)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "chunkID", 
      "destrIndex", 
      "enableHavok"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._getOrCreateStaticHavokFashion

- Kind: function
- Signature: (spaceID, chunkID, destrIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "spaceID", 
      "chunkID", 
      "destrIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles._printErrDescNotAvailable

- Kind: function
- Signature: (spaceID, chunkID, destrIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "spaceID", 
      "chunkID", 
      "destrIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.clear

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.g_destructiblesAnimator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_DestructiblesAnimator__updateCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesAnimator__isUpdating", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_DestructiblesAnimator__bodies", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "AreaDestructibles._DestructiblesAnimator"
}

### AreaDestructibles.g_destructiblesManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "_DestructiblesManager__savedLoadedChunkIDs", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesManager__loadedChunkIDs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__spaceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DestructiblesManager__damagedModules", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_DestructiblesManager__explodedDestructibles", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_DestructiblesManager__destructiblesWaitDestroy", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "forceNoAnimation", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_DestructiblesManager__lifetimeEffects", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__ctrls", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__effectsResourceRefs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__savedSpaceID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesManager__structuresEffects", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__destrInitialMatrices", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__projectileExplosions", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_DestructiblesManager__isPaused", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AreaDestructibles.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.isPlayerAccount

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
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaDestructibles.namedtuple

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

### AreaDestructibles.partial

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

### AreaDestructibles.perf_counter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clock() -> floating point number\n\nReturn the CPU time or real time since the start of the process or since\nthe first call to clock().  This has as much precision as the system\nrecords.", 
    "kind": "native_callable"
  }
}

### AreaDestructibles.viewitems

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

### AreaDestructibles.viewvalues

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

### AreaDestructibles.xrange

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

- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedFragiles (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedModules (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestructibleDestroy (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenColumns (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenTrees (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.isDestructibleBroken (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.onEnterWorld (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.onLeaveWorld (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.setPause (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.set_destroyedFragiles (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.set_destroyedModules (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.set_fallenColumns (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — DECLARES_METHOD → AreaDestructibles.AreaDestructibles.set_fallenTrees (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AreaDestructibles.ClientDestructiblesCache — DECLARES_METHOD → AreaDestructibles.ClientDestructiblesCache.getDestructibleDesc (Runtime class dictionary)
- AreaDestructibles.ClientDestructiblesCache — INHERITS → DestructiblesCache.DestructiblesCache (Runtime class __bases__)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__delayedHavokExplosion (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyDestructible (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyFragile (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyModule (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__dropDestructible (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__getDestrInitialMatrix (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__getEffectParams (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__launchEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__launchFallEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__launchTreeFallEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__logErrorTooMuchDestructibles (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__onResourceLoad (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__pickPrefferedTiltAngle (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__playModuleDestructionAnimation (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__reduceExplosionCacheByTimeout (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__setFragileDestroyed (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__setModuleDestroyed (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__startLifetimeEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__stopLifetimeEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDown (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDownWithEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._addController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager._delController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.clear (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.getController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.getSpaceID (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.isChunkLoaded (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onAfterReplayTimeWarp (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onBeforeReplayTimeWarp (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onChunkLoad (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onChunkLoose (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onPlayModuleDestructionAnimation (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.onProjectileExploded (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.orderDestructibleDestroy (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.setPause (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — DECLARES_METHOD → AreaDestructibles.DestructiblesManager.startSpace (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaDestructibles.LaunchEffectArgs — DECLARES_METHOD → AreaDestructibles.LaunchEffectArgs._asdict (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs — DECLARES_METHOD → AreaDestructibles.LaunchEffectArgs._make (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs — DECLARES_METHOD → AreaDestructibles.LaunchEffectArgs._replace (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.chunkID (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.destrIndex (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.destrType (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.dir (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.effectCategory (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.effectName (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.effectType (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.isHavokSpawnedDestructibles (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.moduleIndex (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.pos (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — DECLARES_PROPERTY → AreaDestructibles.LaunchEffectArgs.scale (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__moveBody (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__positionBodyModel (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__startUpdate (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__stopUpdate (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__update (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__updateCallback (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator.clear (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator.showFall (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — DECLARES_METHOD → AreaDestructibles._DestructiblesAnimator.showFallTree (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaDestructibles.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaDestructibles.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaDestructibles — EXPOSES_RUNTIME_INSTANCE → AreaDestructibles.DestructiblesManager (Instance found in module global namespace)
- AreaDestructibles — EXPOSES_RUNTIME_INSTANCE → AreaDestructibles._DestructiblesAnimator (Instance found in module global namespace)
- AreaDestructibles — IMPORTS → BigWorld (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → DestructiblesCache (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → Math (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → WWISE (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → math (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → physics_shared (Runtime module namespace reference)
- AreaDestructibles — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:20Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 90 relationships.
