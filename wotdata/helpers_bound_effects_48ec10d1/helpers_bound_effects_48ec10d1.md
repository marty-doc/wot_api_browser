# helpers.bound_effects runtime API

- Module: helpers.bound_effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:14Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### helpers.bound_effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.EffectsListPlayer", 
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

### helpers.bound_effects.ModelBoundEffects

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

### helpers.bound_effects.ModelBoundEffects.addNew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects", 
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

### helpers.bound_effects.ModelBoundEffects.addNewToNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects", 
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

### helpers.bound_effects.ModelBoundEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects", 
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

### helpers.bound_effects.ModelBoundEffects.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects", 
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

### helpers.bound_effects.ModelBoundEffects.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.ModelBoundEffects", 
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

### helpers.bound_effects.StaticSceneBoundEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "callbackOnStop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bound_effects.StaticSceneBoundEffects.addNew

- Kind: method
- Signature: (self, position, effectsList, keyPoints, callbackOnStop, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "effectsList", 
      "keyPoints", 
      "callbackOnStop"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.bound_effects.StaticSceneBoundEffects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bound_effects.StaticSceneBoundEffects.stop

- Kind: method
- Signature: (self, effectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bound_effects.StaticSceneBoundEffects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bound_effects.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bound_effects.listitems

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
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bound_effects.partial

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

- 2026-12-17T12:50:14Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
