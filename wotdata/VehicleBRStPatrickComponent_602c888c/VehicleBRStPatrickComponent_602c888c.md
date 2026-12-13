# VehicleBRStPatrickComponent runtime API

- Module: VehicleBRStPatrickComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:31Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### VehicleBRStPatrickComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "LOG_DEBUG", 
    "VehicleBRStPatrickComponent", 
    "absolute_import"
  ]
}

### VehicleBRStPatrickComponent.DynamicScriptComponent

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

### VehicleBRStPatrickComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRStPatrickComponent.DynamicScriptComponent"
}

### VehicleBRStPatrickComponent.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleBRStPatrickComponent.VehicleBRStPatrickComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleBRStPatrickComponent__observedVehicleMatches", 
    "onCoinsAdded", 
    "set_coinsCount", 
    "set_teammateCoinsCount", 
    "totalCoins"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleBRStPatrickComponent.VehicleBRStPatrickComponent._VehicleBRStPatrickComponent__observedVehicleMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.VehicleBRStPatrickComponent"
}

### VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.set_coinsCount

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.VehicleBRStPatrickComponent"
}

### VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.set_teammateCoinsCount

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRStPatrickComponent.VehicleBRStPatrickComponent"
}

### VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.totalCoins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRStPatrickComponent.VehicleBRStPatrickComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRStPatrickComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRStPatrickComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRStPatrickComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleBRStPatrickComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRStPatrickComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleBRStPatrickComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRStPatrickComponent.VehicleBRStPatrickComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.VehicleBRStPatrickComponent._VehicleBRStPatrickComponent__observedVehicleMatches (Runtime class dictionary)
- VehicleBRStPatrickComponent.VehicleBRStPatrickComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.set_coinsCount (Runtime class dictionary)
- VehicleBRStPatrickComponent.VehicleBRStPatrickComponent — DECLARES_METHOD → VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.set_teammateCoinsCount (Runtime class dictionary)
- VehicleBRStPatrickComponent.VehicleBRStPatrickComponent — DECLARES_PROPERTY → VehicleBRStPatrickComponent.VehicleBRStPatrickComponent.totalCoins (Runtime property descriptor)
- VehicleBRStPatrickComponent.VehicleBRStPatrickComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRStPatrickComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleBRStPatrickComponent — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:31Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
