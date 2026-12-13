# AvatarPositionControl runtime API

- Module: AvatarPositionControl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:41Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### AvatarPositionControl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AvatarPositionControl", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ConsistentMatrices", 
    "Event", 
    "Math", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "logging", 
    "math_utils", 
    "weakref"
  ]
}

### AvatarPositionControl.AvatarPositionControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FOLLOW_CAMERA_MAX_DEVIATION", 
    "_AvatarPositionControl__doBind", 
    "_AvatarPositionControl__doUnbind", 
    "_AvatarPositionControl__followCameraTick", 
    "_AvatarPositionControl__resetSwitching", 
    "bindToVehicle", 
    "destroy", 
    "followCamera", 
    "getFollowCamera", 
    "isSwitching", 
    "moveTo", 
    "onAvatarVehicleChanged", 
    "switchViewpoint"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doBind

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doUnbind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__followCameraTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__resetSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.bindToVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.followCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.getFollowCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.isSwitching

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.moveTo

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.onAvatarVehicleChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.AvatarPositionControl.switchViewpoint

- Kind: method
- Signature: (self, isViewpoint, vehOrPointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

### AvatarPositionControl.CallbackDelayer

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

### AvatarPositionControl.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

### AvatarPositionControl.ConsistentMatrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsistentMatrices__linkOwnVehicle", 
    "_ConsistentMatrices__setTarget", 
    "attachedVehicleMatrix", 
    "notifyEnterWorld", 
    "notifyLeaveWorld", 
    "notifyPreBind", 
    "notifyVehicleChanged", 
    "notifyVehicleLoaded", 
    "notifyViewPointChanged", 
    "ownVehicleMatrix", 
    "ownVehicleTurretMProv"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__linkOwnVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__setTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.attachedVehicleMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyEnterWorld

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyLeaveWorld

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyPreBind

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyVehicleChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyVehicleLoaded

- Kind: method
- Signature: (self, avatar, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.notifyViewPointChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.ownVehicleMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.ConsistentMatrices.ownVehicleTurretMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

### AvatarPositionControl.Event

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

### AvatarPositionControl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarPositionControl.Event"
}

### AvatarPositionControl._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doBind (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doUnbind (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__followCameraTick (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__resetSwitching (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.bindToVehicle (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.destroy (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.followCamera (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.getFollowCamera (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.moveTo (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_METHOD → AvatarPositionControl.AvatarPositionControl.switchViewpoint (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl — DECLARES_PROPERTY → AvatarPositionControl.AvatarPositionControl.isSwitching (Runtime property descriptor)
- AvatarPositionControl.AvatarPositionControl — DECLARES_PROPERTY → AvatarPositionControl.AvatarPositionControl.onAvatarVehicleChanged (Runtime property descriptor)
- AvatarPositionControl.AvatarPositionControl — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — DECLARES_METHOD → AvatarPositionControl.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__linkOwnVehicle (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__setTarget (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyEnterWorld (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyLeaveWorld (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyPreBind (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyVehicleChanged (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyVehicleLoaded (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_METHOD → AvatarPositionControl.ConsistentMatrices.notifyViewPointChanged (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices — DECLARES_PROPERTY → AvatarPositionControl.ConsistentMatrices.attachedVehicleMatrix (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices — DECLARES_PROPERTY → AvatarPositionControl.ConsistentMatrices.ownVehicleMatrix (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices — DECLARES_PROPERTY → AvatarPositionControl.ConsistentMatrices.ownVehicleTurretMProv (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarPositionControl.Event — DECLARES_METHOD → AvatarPositionControl.Event.clear (Runtime class dictionary)
- AvatarPositionControl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- AvatarPositionControl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarPositionControl — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → Math (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → constants (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → logging (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarPositionControl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 42 relationships.
