# DestructibleEntityState runtime API

- Module: DestructibleEntityState
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:10Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### DestructibleEntityState

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
  "attribute_count": 6, 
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
  "attribute_count": 14, 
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
  "attribute_count": 20, 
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
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__stopEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.activate

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.collideAllWorld

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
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
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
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
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.isTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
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
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.onResourcesLoaded

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.prereqs

- Kind: method
- Signature: (self, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.reduceSegmentLength

- Kind: method
- Signature: (self, hitCompIndx, segStart, segEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityState.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

### DestructibleEntityState.DestructibleEntityStatesSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "DestructibleEntityState.DestructibleEntityStatesSystem"
}

### DestructibleEntityState.DestructibleStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Kind: method
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Kind: method
- Signature: (self, damageSticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.DestructibleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.DestructibleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.DestructibleStickers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

### DestructibleEntityState.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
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
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

### DestructibleEntityState.GameObjectHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

### DestructibleEntityState.GameObjectHolder._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleEntityState.GameObjectHolder"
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
  "attribute_count": 6, 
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
  "callable": true
}

### DestructibleEntityState.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructibleEntityState.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:40:10Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 52 relationships.
