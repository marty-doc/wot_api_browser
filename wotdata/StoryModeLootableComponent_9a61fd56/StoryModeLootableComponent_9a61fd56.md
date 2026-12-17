# StoryModeLootableComponent runtime API

- Module: StoryModeLootableComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:31Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### StoryModeLootableComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 8, 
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
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeLootableComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 4, 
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
  "owner_class": "StoryModeLootableComponent.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "StoryModeLootableComponent.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeLootableComponent.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 0, 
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
  "attribute_count": 5, 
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
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeLootableComponent.StoryModeLootableComponent._onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeLootableComponent.StoryModeLootableComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeLootableComponent.StoryModeLootableComponent.set_startTime

- Kind: method
- Signature: (self, prevValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeLootableComponent.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:13:31Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 23 relationships.
