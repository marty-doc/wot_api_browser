# AvatarInputHandler.StrategicCamerasInterpolator runtime API

- Module: AvatarInputHandler.StrategicCamerasInterpolator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:41Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### AvatarInputHandler.StrategicCamerasInterpolator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "EventManager", 
    "Math", 
    "StrategicCamerasInterpolator", 
    "_EASING_METHOD", 
    "_INTERPOLATION_TIME", 
    "absolute_import", 
    "math_utils"
  ]
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer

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

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer"
}

### AvatarInputHandler.StrategicCamerasInterpolator.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### AvatarInputHandler.StrategicCamerasInterpolator.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.Event"
}

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

### AvatarInputHandler.StrategicCamerasInterpolator.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.EventManager"
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrategicCamerasInterpolator__cameraUpdate", 
    "_StrategicCamerasInterpolator__setupCamera", 
    "destroy", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

### AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.enable

- Kind: method
- Signature: (self, initialState, finalState, initialFov, finalFov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator"
}

### AvatarInputHandler.StrategicCamerasInterpolator._EASING_METHOD

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.StrategicCamerasInterpolator._INTERPOLATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.EventManager.clear (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.EventManager.register (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager — DECLARES_PROPERTY → AvatarInputHandler.StrategicCamerasInterpolator.EventManager.hasAnyListener (Runtime property descriptor)
- AvatarInputHandler.StrategicCamerasInterpolator.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.Event — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.Event.clear (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.destroy (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.disable (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator.enable (Runtime class dictionary)
- AvatarInputHandler.StrategicCamerasInterpolator.StrategicCamerasInterpolator — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.StrategicCamerasInterpolator — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.StrategicCamerasInterpolator — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.StrategicCamerasInterpolator — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
