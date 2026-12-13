# helpers.bound_effects runtime API

- Module: helpers.bound_effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:14Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### helpers.bound_effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "EffectsListPlayer", 
    "ModelBoundEffects", 
    "StaticSceneBoundEffects", 
    "absolute_import", 
    "helpers", 
    "listitems", 
    "partial"
  ]
}

### helpers.bound_effects.EffectsListPlayer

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

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer"
}

### helpers.bound_effects.ModelBoundEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### helpers.bound_effects.ModelBoundEffects.addNew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects"
}

### helpers.bound_effects.ModelBoundEffects.addNewToNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects"
}

### helpers.bound_effects.ModelBoundEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects"
}

### helpers.bound_effects.ModelBoundEffects.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects"
}

### helpers.bound_effects.ModelBoundEffects.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects"
}

### helpers.bound_effects.StaticSceneBoundEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_StaticSceneBoundEffects__callbackBeforeDestroy", 
    "addNew", 
    "destroy", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.bound_effects.StaticSceneBoundEffects._StaticSceneBoundEffects__callbackBeforeDestroy

- Kind: method
- Signature: (self, effectID, callbackOnStop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects"
}

### helpers.bound_effects.StaticSceneBoundEffects.addNew

- Kind: method
- Signature: (self, position, effectsList, keyPoints, callbackOnStop, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects"
}

### helpers.bound_effects.StaticSceneBoundEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects"
}

### helpers.bound_effects.StaticSceneBoundEffects.stop

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects"
}

### helpers.bound_effects.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.bound_effects.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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

- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer.play (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_METHOD → helpers.bound_effects.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.bound_effects.EffectsListPlayer — DECLARES_PROPERTY → helpers.bound_effects.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.bound_effects.EffectsListPlayer — DECLARES_PROPERTY → helpers.bound_effects.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.bound_effects.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bound_effects.ModelBoundEffects — DECLARES_METHOD → helpers.bound_effects.ModelBoundEffects.addNew (Runtime class dictionary)
- helpers.bound_effects.ModelBoundEffects — DECLARES_METHOD → helpers.bound_effects.ModelBoundEffects.addNewToNode (Runtime class dictionary)
- helpers.bound_effects.ModelBoundEffects — DECLARES_METHOD → helpers.bound_effects.ModelBoundEffects.destroy (Runtime class dictionary)
- helpers.bound_effects.ModelBoundEffects — DECLARES_METHOD → helpers.bound_effects.ModelBoundEffects.reattachTo (Runtime class dictionary)
- helpers.bound_effects.ModelBoundEffects — DECLARES_METHOD → helpers.bound_effects.ModelBoundEffects.stop (Runtime class dictionary)
- helpers.bound_effects.ModelBoundEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bound_effects.StaticSceneBoundEffects — DECLARES_METHOD → helpers.bound_effects.StaticSceneBoundEffects._StaticSceneBoundEffects__callbackBeforeDestroy (Runtime class dictionary)
- helpers.bound_effects.StaticSceneBoundEffects — DECLARES_METHOD → helpers.bound_effects.StaticSceneBoundEffects.addNew (Runtime class dictionary)
- helpers.bound_effects.StaticSceneBoundEffects — DECLARES_METHOD → helpers.bound_effects.StaticSceneBoundEffects.destroy (Runtime class dictionary)
- helpers.bound_effects.StaticSceneBoundEffects — DECLARES_METHOD → helpers.bound_effects.StaticSceneBoundEffects.stop (Runtime class dictionary)
- helpers.bound_effects.StaticSceneBoundEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bound_effects.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bound_effects — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.bound_effects — IMPORTS → helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:14Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
