# LSVehicleFeedbackComponent runtime API

- Module: LSVehicleFeedbackComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:58Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleFeedbackComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleFeedbackComponent", 
    "absolute_import"
  ]
}

### LSVehicleFeedbackComponent.DynamicScriptComponent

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

### LSVehicleFeedbackComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFeedbackComponent.DynamicScriptComponent"
}

### LSVehicleFeedbackComponent.LSVehicleFeedbackComponent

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

- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleFeedbackComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleFeedbackComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleFeedbackComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleFeedbackComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleFeedbackComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleFeedbackComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleFeedbackComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleFeedbackComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleFeedbackComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleFeedbackComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleFeedbackComponent.LSVehicleFeedbackComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:58Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
