# GrinchRage runtime API

- Module: GrinchRage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchRage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchRage", 
    "absolute_import"
  ]
}

### GrinchRage.DynamicScriptComponent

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

### GrinchRage.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

### GrinchRage.GrinchRage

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

- GrinchRage.DynamicScriptComponent — DECLARES_METHOD → GrinchRage.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent — DECLARES_METHOD → GrinchRage.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent — DECLARES_METHOD → GrinchRage.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent — DECLARES_METHOD → GrinchRage.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRage.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRage.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRage.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRage.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchRage.GrinchRage — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
