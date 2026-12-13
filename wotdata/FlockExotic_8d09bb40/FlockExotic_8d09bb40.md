# FlockExotic runtime API

- Module: FlockExotic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:16Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### FlockExotic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "CallbackDelayer", 
    "FlockExotic", 
    "FlockLike", 
    "FlockManager", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Math", 
    "_MATH_2PI", 
    "absolute_import", 
    "division", 
    "math", 
    "partial", 
    "random"
  ]
}

### FlockExotic.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### FlockExotic.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.CallbackDelayer"
}

### FlockExotic.FlockExotic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FlockExotic__createMotor", 
    "_FlockExotic__getRandomSpawnPos", 
    "_FlockExotic__getRandomTargetPos", 
    "_FlockExotic__loadModels", 
    "_FlockExotic__removeModel", 
    "_FlockExotic__removeModels", 
    "name", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTrigger", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "Flock.FlockLike", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### FlockExotic.FlockExotic._FlockExotic__createMotor

- Kind: method
- Signature: (self, positionStart, positionEnd, speed, flightTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__getRandomSpawnPos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__getRandomTargetPos

- Kind: method
- Signature: (self, startPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__loadModels

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__removeModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic._FlockExotic__removeModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.onTrigger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockExotic.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockExotic"
}

### FlockExotic.FlockLike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_DIST_SQ", 
    "_FlockLike__SoundNames", 
    "_addSound", 
    "_delSound", 
    "_getModelsToLoad", 
    "_loadModels", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlockExotic.FlockLike._addSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockLike"
}

### FlockExotic.FlockLike._delSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockLike"
}

### FlockExotic.FlockLike._getModelsToLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockLike"
}

### FlockExotic.FlockLike._loadModels

- Kind: method
- Signature: (self, prereqs, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockLike"
}

### FlockExotic.FlockLike.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockExotic.FlockLike"
}

### FlockExotic.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### FlockExotic.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### FlockExotic._MATH_2PI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### FlockExotic.partial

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

- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer.delayCallback (Runtime class dictionary)
- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer.destroy (Runtime class dictionary)
- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- FlockExotic.CallbackDelayer — DECLARES_METHOD → FlockExotic.CallbackDelayer.stopCallback (Runtime class dictionary)
- FlockExotic.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__createMotor (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__getRandomSpawnPos (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__getRandomTargetPos (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__loadModels (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__removeModel (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic._FlockExotic__removeModels (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic.name (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic.onEnterWorld (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic.onLeaveWorld (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic.onTrigger (Runtime class dictionary)
- FlockExotic.FlockExotic — DECLARES_METHOD → FlockExotic.FlockExotic.prerequisites (Runtime class dictionary)
- FlockExotic.FlockExotic — INHERITS → BigWorld.Entity (Runtime class __bases__)
- FlockExotic.FlockExotic — INHERITS → Flock.FlockLike (Runtime class __bases__)
- FlockExotic.FlockExotic — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- FlockExotic.FlockLike — DECLARES_METHOD → FlockExotic.FlockLike._addSound (Runtime class dictionary)
- FlockExotic.FlockLike — DECLARES_METHOD → FlockExotic.FlockLike._delSound (Runtime class dictionary)
- FlockExotic.FlockLike — DECLARES_METHOD → FlockExotic.FlockLike._getModelsToLoad (Runtime class dictionary)
- FlockExotic.FlockLike — DECLARES_METHOD → FlockExotic.FlockLike._loadModels (Runtime class dictionary)
- FlockExotic.FlockLike — DECLARES_METHOD → FlockExotic.FlockLike.destroy (Runtime class dictionary)
- FlockExotic.FlockLike — INHERITS → __builtin__.object (Runtime class __bases__)
- FlockExotic.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- FlockExotic — IMPORTS → AnimationSequence (Runtime module namespace reference)
- FlockExotic — IMPORTS → BigWorld (Runtime module namespace reference)
- FlockExotic — IMPORTS → FlockManager (Runtime module namespace reference)
- FlockExotic — IMPORTS → Math (Runtime module namespace reference)
- FlockExotic — IMPORTS → math (Runtime module namespace reference)
- FlockExotic — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 34 relationships.
