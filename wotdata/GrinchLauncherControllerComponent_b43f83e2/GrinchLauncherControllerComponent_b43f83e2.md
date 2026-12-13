# GrinchLauncherControllerComponent runtime API

- Module: GrinchLauncherControllerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:31Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### GrinchLauncherControllerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "GrinchLauncherControllerComponent", 
    "TYPE_CHECKING", 
    "absolute_import"
  ]
}

### GrinchLauncherControllerComponent.DynamicScriptComponent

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

### GrinchLauncherControllerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.Event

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

### GrinchLauncherControllerComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.Event"
}

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "set_launcherState", 
    "updateState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.set_launcherState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.GrinchLauncherControllerComponent"
}

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.updateState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchLauncherControllerComponent.GrinchLauncherControllerComponent"
}

### GrinchLauncherControllerComponent.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchLauncherControllerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchLauncherControllerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchLauncherControllerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchLauncherControllerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchLauncherControllerComponent.Event — DECLARES_METHOD → GrinchLauncherControllerComponent.Event.clear (Runtime class dictionary)
- GrinchLauncherControllerComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.set_launcherState (Runtime class dictionary)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent — DECLARES_METHOD → GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.updateState (Runtime class dictionary)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
