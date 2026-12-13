# StoryModeLootableComponent runtime API

- Module: StoryModeLootableComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:48Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### StoryModeLootableComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "EventManager", 
    "List", 
    "Math", 
    "SafeEvent", 
    "StoryModeLootableComponent", 
    "absolute_import"
  ]
}

### StoryModeLootableComponent.DynamicScriptComponent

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

### StoryModeLootableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent"
}

### StoryModeLootableComponent.EventManager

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

### StoryModeLootableComponent.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.EventManager"
}

### StoryModeLootableComponent.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeLootableComponent.EventManager"
}

### StoryModeLootableComponent.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.EventManager"
}

### StoryModeLootableComponent.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### StoryModeLootableComponent.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### StoryModeLootableComponent.StoryModeLootableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PREFAB_URL_BY_STYLE", 
    "_loadPrefab", 
    "_onPrefabLoaded", 
    "onDestroy", 
    "set_startTime"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### StoryModeLootableComponent.StoryModeLootableComponent._loadPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent"
}

### StoryModeLootableComponent.StoryModeLootableComponent._onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent"
}

### StoryModeLootableComponent.StoryModeLootableComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent"
}

### StoryModeLootableComponent.StoryModeLootableComponent.set_startTime

- Kind: method
- Signature: (self, prevValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeLootableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeLootableComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeLootableComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeLootableComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeLootableComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeLootableComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeLootableComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeLootableComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeLootableComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeLootableComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeLootableComponent.EventManager — DECLARES_METHOD → StoryModeLootableComponent.EventManager.clear (Runtime class dictionary)
- StoryModeLootableComponent.EventManager — DECLARES_METHOD → StoryModeLootableComponent.EventManager.register (Runtime class dictionary)
- StoryModeLootableComponent.EventManager — DECLARES_PROPERTY → StoryModeLootableComponent.EventManager.hasAnyListener (Runtime property descriptor)
- StoryModeLootableComponent.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- StoryModeLootableComponent.List — INHERITS → __builtin__.list (Runtime class __bases__)
- StoryModeLootableComponent.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- StoryModeLootableComponent.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- StoryModeLootableComponent.StoryModeLootableComponent — DECLARES_METHOD → StoryModeLootableComponent.StoryModeLootableComponent._loadPrefab (Runtime class dictionary)
- StoryModeLootableComponent.StoryModeLootableComponent — DECLARES_METHOD → StoryModeLootableComponent.StoryModeLootableComponent._onPrefabLoaded (Runtime class dictionary)
- StoryModeLootableComponent.StoryModeLootableComponent — DECLARES_METHOD → StoryModeLootableComponent.StoryModeLootableComponent.onDestroy (Runtime class dictionary)
- StoryModeLootableComponent.StoryModeLootableComponent — DECLARES_METHOD → StoryModeLootableComponent.StoryModeLootableComponent.set_startTime (Runtime class dictionary)
- StoryModeLootableComponent.StoryModeLootableComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- StoryModeLootableComponent — IMPORTS → CGF (Runtime module namespace reference)
- StoryModeLootableComponent — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:48Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 23 relationships.
