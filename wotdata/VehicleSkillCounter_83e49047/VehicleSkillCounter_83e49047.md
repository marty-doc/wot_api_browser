# VehicleSkillCounter runtime API

- Module: VehicleSkillCounter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:51Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### VehicleSkillCounter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleSkillCounter", 
    "absolute_import"
  ]
}

### VehicleSkillCounter.DynamicScriptComponent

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

### VehicleSkillCounter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

### VehicleSkillCounter.VehicleSkillCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleSkillCounter__updateCounter", 
    "_onAvatarReady", 
    "set_counterValue"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleSkillCounter.VehicleSkillCounter._VehicleSkillCounter__updateCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

### VehicleSkillCounter.VehicleSkillCounter._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

### VehicleSkillCounter.VehicleSkillCounter.set_counterValue

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleSkillCounter.DynamicScriptComponent — DECLARES_METHOD → VehicleSkillCounter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_METHOD → VehicleSkillCounter.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_METHOD → VehicleSkillCounter.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_METHOD → VehicleSkillCounter.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_PROPERTY → VehicleSkillCounter.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_PROPERTY → VehicleSkillCounter.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_PROPERTY → VehicleSkillCounter.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent — DECLARES_PROPERTY → VehicleSkillCounter.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleSkillCounter.VehicleSkillCounter — DECLARES_METHOD → VehicleSkillCounter.VehicleSkillCounter._VehicleSkillCounter__updateCounter (Runtime class dictionary)
- VehicleSkillCounter.VehicleSkillCounter — DECLARES_METHOD → VehicleSkillCounter.VehicleSkillCounter._onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.VehicleSkillCounter — DECLARES_METHOD → VehicleSkillCounter.VehicleSkillCounter.set_counterValue (Runtime class dictionary)
- VehicleSkillCounter.VehicleSkillCounter — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:51Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
