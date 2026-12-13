# GrinchScoreComponent runtime API

- Module: GrinchScoreComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:02Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### GrinchScoreComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CGF", 
    "DynamicScriptComponent", 
    "Event", 
    "GrinchScoreComponent", 
    "_cancelPairs", 
    "_diff", 
    "_logger", 
    "_unpackIdValue", 
    "absolute_import", 
    "logging", 
    "splitVehiclePresentPoints", 
    "typing"
  ]
}

### GrinchScoreComponent.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### GrinchScoreComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### GrinchScoreComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

### GrinchScoreComponent.GrinchScoreComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_GrinchScoreComponent__refreshCarriedPresents", 
    "_GrinchScoreComponent__reportPresentsToSounds", 
    "_GrinchScoreComponent__resetPresentLogPivot", 
    "_onAvatarReady", 
    "getStandingPresents", 
    "getTeamScore", 
    "getVehicleLimit", 
    "getVehiclePoints", 
    "getVehiclePresents", 
    "getVehicleTotalScore", 
    "onDestroy", 
    "set_teamPresentLog", 
    "set_teamScore", 
    "set_vehicleLimits", 
    "set_vehiclePoints", 
    "set_vehicleTotalScore"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__refreshCarriedPresents

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__reportPresentsToSounds

- Kind: method
- Signature: (self, prev, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__resetPresentLogPivot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getStandingPresents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getTeamScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getVehicleLimit

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getVehiclePoints

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getVehiclePresents

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.getVehicleTotalScore

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.set_teamPresentLog

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.set_teamScore

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.set_vehicleLimits

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.set_vehiclePoints

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent.GrinchScoreComponent.set_vehicleTotalScore

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

### GrinchScoreComponent._cancelPairs

- Kind: function
- Signature: (log_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchScoreComponent._diff

- Kind: function
- Signature: (old, new)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchScoreComponent._logger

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

### GrinchScoreComponent._unpackIdValue

- Kind: function
- Signature: (entries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchScoreComponent.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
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

- GrinchScoreComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchScoreComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchScoreComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchScoreComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchScoreComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchScoreComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchScoreComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchScoreComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchScoreComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__refreshCarriedPresents (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__reportPresentsToSounds (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__resetPresentLogPivot (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent._onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getStandingPresents (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getTeamScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getVehicleLimit (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getVehiclePoints (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getVehiclePresents (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.getVehicleTotalScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.onDestroy (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.set_teamPresentLog (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.set_teamScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.set_vehicleLimits (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.set_vehiclePoints (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — DECLARES_METHOD → GrinchScoreComponent.GrinchScoreComponent.set_vehicleTotalScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchScoreComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- GrinchScoreComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- GrinchScoreComponent — IMPORTS → CGF (Runtime module namespace reference)
- GrinchScoreComponent — IMPORTS → Event (Runtime module namespace reference)
- GrinchScoreComponent — IMPORTS → logging (Runtime module namespace reference)
- GrinchScoreComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
