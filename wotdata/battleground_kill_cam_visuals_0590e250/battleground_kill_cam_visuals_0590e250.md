# battleground.kill_cam_visuals runtime API

- Module: battleground.kill_cam_visuals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:40Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### battleground.kill_cam_visuals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "EffectsController", 
    "HighlightComponent", 
    "IBattleDynamicObjectsCache", 
    "ImpactZoneComponent", 
    "LINE_WIDTH", 
    "List", 
    "Math", 
    "_BOUND_MODELS_IMPACT_OFFSET", 
    "_DOTS_SPACING", 
    "_KillCamEffectDynObjects", 
    "_LENGTH_FACTOR", 
    "_UNSPOTTED_CONE_MAX_PITCH", 
    "_UNSPOTTED_CONE_RANDOM_OFFSET", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "logging", 
    "math", 
    "math_utils", 
    "partial", 
    "typing"
  ]
}

### battleground.kill_cam_visuals.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### battleground.kill_cam_visuals.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.kill_cam_visuals.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.kill_cam_visuals.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EffectsController__getLoadCallback", 
    "_EffectsController__removeEdgeDrawer", 
    "_EffectsController__removeGameObjects", 
    "_EffectsController__setTransformToGameObject", 
    "_EffectsController__spawnExplosionSphere", 
    "_EffectsController__spawnHitCone", 
    "_EffectsController__spawnImpactPoint", 
    "_EffectsController__spawnImpactZone", 
    "_EffectsController__spawnShellTrajectory", 
    "_EffectsController__spawnSpacedArmorImpactPoint", 
    "_EffectsController__spawnSpacedArmorLine", 
    "destroy", 
    "displayKillCamEffects", 
    "hideEdges"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__getLoadCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__removeEdgeDrawer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__removeGameObjects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__setTransformToGameObject

- Kind: method
- Signature: (pending, queue, scale, rotationYPR, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "pending", 
      "queue", 
      "scale", 
      "rotationYPR", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnExplosionSphere

- Kind: method
- Signature: (self, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "radius"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnHitCone

- Kind: method
- Signature: (self, hitPosition, originPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitPosition", 
      "originPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactPoint

- Kind: method
- Signature: (self, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactZone

- Kind: method
- Signature: (self, segments, vehicleAppearance, maxComponentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "segments", 
      "vehicleAppearance", 
      "maxComponentIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnShellTrajectory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "points", 
      "isSpgShot", 
      "isRicochet"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorImpactPoint

- Kind: method
- Signature: (self, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorLine

- Kind: method
- Signature: (self, originPosition, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "originPosition", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController.displayKillCamEffects

- Kind: method
- Signature: (self, vehicleAppearance, maxComponentIndex, hasProjectilePierced, hasNonPiercedDamage, isSPG, isSpotted, isShellHE, explosionRadius, trajectoryPoints, segments, impactPoint, isRicochet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "vehicleAppearance", 
      "maxComponentIndex", 
      "hasProjectilePierced", 
      "hasNonPiercedDamage", 
      "isSPG", 
      "isSpotted", 
      "isShellHE", 
      "explosionRadius", 
      "trajectoryPoints", 
      "segments", 
      "impactPoint", 
      "isRicochet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.EffectsController.hideEdges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.HighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals.ImpactZoneComponent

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

### battleground.kill_cam_visuals.LINE_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battleground.kill_cam_visuals.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battleground.kill_cam_visuals._BOUND_MODELS_IMPACT_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.kill_cam_visuals._DOTS_SPACING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.kill_cam_visuals._KillCamEffectDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONFIG_NAME", 
    "_ROOT_SECTION_NAME", 
    "_init"
  ], 
  "bases": [
    "dyn_objects_cache._FeatureDynObjects"
  ]
}

### battleground.kill_cam_visuals._KillCamEffectDynObjects._init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.kill_cam_visuals._KillCamEffectDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.kill_cam_visuals._LENGTH_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.kill_cam_visuals._UNSPOTTED_CONE_MAX_PITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battleground.kill_cam_visuals._UNSPOTTED_CONE_RANDOM_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battleground.kill_cam_visuals._logger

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

### battleground.kill_cam_visuals.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — DECLARES_METHOD → battleground.kill_cam_visuals.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__getLoadCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__removeEdgeDrawer (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__removeGameObjects (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__setTransformToGameObject (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnExplosionSphere (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnHitCone (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactPoint (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactZone (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnShellTrajectory (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorImpactPoint (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorLine (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController.destroy (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController.displayKillCamEffects (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — DECLARES_METHOD → battleground.kill_cam_visuals.EffectsController.hideEdges (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.kill_cam_visuals.HighlightComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.kill_cam_visuals.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.kill_cam_visuals.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.ImpactZoneComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battleground.kill_cam_visuals.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battleground.kill_cam_visuals._KillCamEffectDynObjects — DECLARES_METHOD → battleground.kill_cam_visuals._KillCamEffectDynObjects._init (Runtime class dictionary)
- battleground.kill_cam_visuals._KillCamEffectDynObjects — INHERITS → dyn_objects_cache._FeatureDynObjects (Runtime class __bases__)
- battleground.kill_cam_visuals.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.kill_cam_visuals — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → CGF (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → Math (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → logging (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → math (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → math_utils (Runtime module namespace reference)
- battleground.kill_cam_visuals — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:40Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 43 relationships.
