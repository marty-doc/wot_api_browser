# LSVehicleMultiAuraHandlerComponent runtime API

- Module: LSVehicleMultiAuraHandlerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:00Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleMultiAuraHandlerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleMultiAuraHandlerComponent", 
    "absolute_import"
  ]
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent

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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.LSVehicleMultiAuraHandlerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleMultiAuraHandlerComponent.LSVehicleMultiAuraHandlerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:00Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
