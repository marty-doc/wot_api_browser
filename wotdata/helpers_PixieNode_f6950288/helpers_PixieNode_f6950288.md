# helpers.PixieNode runtime API

- Module: helpers.PixieNode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:21Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### helpers.PixieNode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseNodeEffect", 
    "BigWorld", 
    "EffectNode", 
    "EffectsListPlayer", 
    "Math", 
    "NodeEffectList", 
    "PixieBG", 
    "PixieCache", 
    "PixieEffect", 
    "absolute_import", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### helpers.PixieNode.BaseNodeEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_enabled", 
    "attach", 
    "detach", 
    "enabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.BaseNodeEffect.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

### helpers.PixieNode.BaseNodeEffect.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

### helpers.PixieNode.BaseNodeEffect.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

### helpers.PixieNode.EffectNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EFFECT_ID", 
    "EFFECT_LIST", 
    "EFFECT_TTL", 
    "_EffectNode__drawOrder", 
    "_EffectNode__effects", 
    "_EffectNode__node", 
    "_EffectNode__nodeDefaultLocalTranslation", 
    "_EffectNode__nodeName", 
    "_EffectNode__remappedNode", 
    "_EffectNode__waterY", 
    "_PIXIE_ENABLED", 
    "_PIXIE_NAME", 
    "_PIXIE_REF", 
    "_PIXIE_TTL", 
    "correctWater", 
    "deactivate", 
    "destroy", 
    "enable", 
    "node", 
    "nodeName", 
    "remapNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.EffectNode.correctWater

- Kind: method
- Signature: (self, waterShiftRel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.remapNode

- Kind: method
- Signature: (self, fromNode, toNode, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectsListPlayer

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

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.NodeEffectList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NodeEffectList__model", 
    "_NodeEffectList__node", 
    "_NodeEffectList__player", 
    "_NodeEffectList__timeLine", 
    "attach", 
    "deactivate", 
    "detach"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

### helpers.PixieNode.NodeEffectList.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

### helpers.PixieNode.NodeEffectList.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

### helpers.PixieNode.NodeEffectList.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

### helpers.PixieNode.PixieBG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.PixieBG.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.enablePixie

- Kind: method
- Signature: (pixie, turnOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.force

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.onLoad

- Kind: method
- Signature: (pixieBGRef, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.onPixieLoaded

- Kind: method
- Signature: (self, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.scale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.stopEmission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieBG.stopLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG"
}

### helpers.PixieNode.PixieCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "decref", 
    "getPixie", 
    "incref", 
    "onPixieLoaded", 
    "pixieCache", 
    "pixiesCount", 
    "refCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.PixieCache.decref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache"
}

### helpers.PixieNode.PixieCache.getPixie

- Kind: method
- Signature: (name, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache"
}

### helpers.PixieNode.PixieCache.incref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache"
}

### helpers.PixieNode.PixieCache.onPixieLoaded

- Kind: method
- Signature: (pixieBG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache"
}

### helpers.PixieNode.PixieEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PixieEffect__attach", 
    "_PixieEffect__attachTTL", 
    "_PixieEffect__detach", 
    "_PixieEffect__detachTTL", 
    "_PixieEffect__effectName", 
    "_PixieEffect__node", 
    "_PixieEffect__pixieRef", 
    "_PixieEffect__ttl", 
    "_PixieEffect__ttlCallback", 
    "attach", 
    "deactivate", 
    "detach", 
    "onLoadedCallback"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

### helpers.PixieNode.PixieEffect._PixieEffect__attach

- Kind: method
- Signature: (self, pixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect._PixieEffect__attachTTL

- Kind: method
- Signature: (self, pixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect._PixieEffect__detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect._PixieEffect__detachTTL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.PixieEffect.onLoadedCallback

- Kind: method
- Signature: (self, pixie, clone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

### helpers.PixieNode.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.PixieNode.viewvalues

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

- helpers.PixieNode.BaseNodeEffect — DECLARES_METHOD → helpers.PixieNode.BaseNodeEffect.attach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect — DECLARES_METHOD → helpers.PixieNode.BaseNodeEffect.detach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect — DECLARES_PROPERTY → helpers.PixieNode.BaseNodeEffect.enabled (Runtime property descriptor)
- helpers.PixieNode.BaseNodeEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.correctWater (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.deactivate (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.destroy (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.enable (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.remapNode (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_PROPERTY → helpers.PixieNode.EffectNode.node (Runtime property descriptor)
- helpers.PixieNode.EffectNode — DECLARES_PROPERTY → helpers.PixieNode.EffectNode.nodeName (Runtime property descriptor)
- helpers.PixieNode.EffectNode — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.play (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_PROPERTY → helpers.PixieNode.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.PixieNode.EffectsListPlayer — DECLARES_PROPERTY → helpers.PixieNode.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.PixieNode.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.attach (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.deactivate (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.detach (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — INHERITS → helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.clear (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.destroy (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.enablePixie (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.force (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.onLoad (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.scale (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.stopEmission (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.stopLoading (Runtime class dictionary)
- helpers.PixieNode.PixieBG — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.decref (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.getPixie (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.incref (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.PixieCache — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__attachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__detachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.deactivate (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.onLoadedCallback (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — INHERITS → helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.PixieNode — IMPORTS → Math (Runtime module namespace reference)
- helpers.PixieNode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:21Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
