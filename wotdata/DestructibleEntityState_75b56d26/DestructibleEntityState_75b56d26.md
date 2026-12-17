# DestructibleEntityState runtime API

- Module: DestructibleEntityState
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:01Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### DestructibleEntityState

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ASSEMBLER_NAME_SUFFIXES", 
    "BigWorld", 
    "CGF", 
    "COLLISION_SEGMENT_LENGTH", 
    "ColliderTypes", 
    "DestructibleEntityState", 
    "DestructibleEntityStatesSystem", 
    "DestructibleStickers", 
    "EffectsListPlayer", 
    "GameObjectHolder", 
    "GenericComponents", 
    "Math", 
    "PART_PROPERTIES", 
    "absolute_import", 
    "destructible_entities", 
    "effectsFromSection", 
    "helpers", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### DestructibleEntityState.ASSEMBLER_NAME_SUFFIXES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PHYSICS", 
    "VISUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleEntityState.COLLISION_SEGMENT_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructibleEntityState.ColliderTypes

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

### DestructibleEntityState.DestructibleEntityState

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

### DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__playEffect

- Kind: method
- Signature: (self, effectName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__stopEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.activate

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.collideAllWorld

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.damageStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.guiNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.isDestructibleComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.isTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.onActivate

- Kind: method
- Signature: (self, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.onResourcesLoaded

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.prereqs

- Kind: method
- Signature: (self, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.reduceSegmentLength

- Kind: method
- Signature: (self, hitCompIndx, segStart, segEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityState.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState", 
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

### DestructibleEntityState.DestructibleEntityStatesSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### DestructibleEntityState.DestructibleEntityStatesSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityStatesSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DestructibleEntityState.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntityState.DestructibleStickers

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

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Kind: method
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Kind: method
- Signature: (self, damageSticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.DestructibleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.DestructibleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.DestructibleStickers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers", 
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

### DestructibleEntityState.EffectsListPlayer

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

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer", 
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

### DestructibleEntityState.GameObjectHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_destroy", 
    "_reset", 
    "gameObject", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleEntityState.GameObjectHolder._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.GameObjectHolder", 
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
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntityState.GameObjectHolder._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.GameObjectHolder", 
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
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntityState.GameObjectHolder.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

### DestructibleEntityState.GameObjectHolder.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

### DestructibleEntityState.PART_PROPERTIES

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

### DestructibleEntityState.effectsFromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructibleEntityState.viewitems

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

### DestructibleEntityState.viewvalues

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

- DestructibleEntityState.ASSEMBLER_NAME_SUFFIXES — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.DestructibleEntityStatesSystem — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityStatesSystem.update (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityStatesSystem — INHERITS → CGF.System (Runtime class __bases__)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__playEffect (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__stopEffect (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.activate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.collideAllWorld (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.deactivate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.destroy (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.isTriggered (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.onActivate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.onResourcesLoaded (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.prereqs (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.reduceSegmentLength (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_METHOD → DestructibleEntityState.DestructibleEntityState.setParent (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntityState.DestructibleEntityState.damageStickers (Runtime property descriptor)
- DestructibleEntityState.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntityState.DestructibleEntityState.guiNode (Runtime property descriptor)
- DestructibleEntityState.DestructibleEntityState — DECLARES_PROPERTY → DestructibleEntityState.DestructibleEntityState.name (Runtime property descriptor)
- DestructibleEntityState.DestructibleEntityState — INHERITS → cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — DECLARES_METHOD → DestructibleEntityState.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer.clear (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer.keyOff (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer.play (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer.reattachTo (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_METHOD → DestructibleEntityState.EffectsListPlayer.stop (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer — DECLARES_PROPERTY → DestructibleEntityState.EffectsListPlayer.effectsList (Runtime property descriptor)
- DestructibleEntityState.EffectsListPlayer — DECLARES_PROPERTY → DestructibleEntityState.EffectsListPlayer.isPlaying (Runtime property descriptor)
- DestructibleEntityState.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.GameObjectHolder — DECLARES_METHOD → DestructibleEntityState.GameObjectHolder._destroy (Runtime class dictionary)
- DestructibleEntityState.GameObjectHolder — DECLARES_METHOD → DestructibleEntityState.GameObjectHolder._reset (Runtime class dictionary)
- DestructibleEntityState.GameObjectHolder — DECLARES_PROPERTY → DestructibleEntityState.GameObjectHolder.gameObject (Runtime property descriptor)
- DestructibleEntityState.GameObjectHolder — DECLARES_PROPERTY → DestructibleEntityState.GameObjectHolder.spaceID (Runtime property descriptor)
- DestructibleEntityState.GameObjectHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.PART_PROPERTIES — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleEntityState — IMPORTS → BigWorld (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → CGF (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → GenericComponents (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → Math (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → destructible_entities (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → helpers (Runtime module namespace reference)
- DestructibleEntityState — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:01Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 52 relationships.
