# LSArenaVehicleKillComponent runtime API

- Module: LSArenaVehicleKillComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:51Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSArenaVehicleKillComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSArenaVehicleKillComponent", 
    "absolute_import"
  ]
}

### LSArenaVehicleKillComponent.DynamicScriptComponent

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

### LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.LSArenaVehicleKillComponent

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

- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaVehicleKillComponent.LSArenaVehicleKillComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:51Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
