# LiveTagsInfoComponent runtime API

- Module: LiveTagsInfoComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:35Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### LiveTagsInfoComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "LiveTagsInfoComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### LiveTagsInfoComponent.DynamicScriptComponent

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

### LiveTagsInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent", 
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

### LiveTagsInfoComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

### LiveTagsInfoComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

### LiveTagsInfoComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent", 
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

### LiveTagsInfoComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

### LiveTagsInfoComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent", 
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

### LiveTagsInfoComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent", 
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

### LiveTagsInfoComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

### LiveTagsInfoComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### LiveTagsInfoComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LiveTagsInfoComponent.LiveTagsInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set_liveTags"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LiveTagsInfoComponent.LiveTagsInfoComponent.set_liveTags

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LiveTagsInfoComponent.LiveTagsInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/LiveTagsInfoComponent.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LiveTagsInfoComponent._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_METHOD → LiveTagsInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_METHOD → LiveTagsInfoComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_METHOD → LiveTagsInfoComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_METHOD → LiveTagsInfoComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → LiveTagsInfoComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → LiveTagsInfoComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → LiveTagsInfoComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → LiveTagsInfoComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LiveTagsInfoComponent.Event — DECLARES_METHOD → LiveTagsInfoComponent.Event.clear (Runtime class dictionary)
- LiveTagsInfoComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- LiveTagsInfoComponent.LiveTagsInfoComponent — DECLARES_METHOD → LiveTagsInfoComponent.LiveTagsInfoComponent.set_liveTags (Runtime class dictionary)
- LiveTagsInfoComponent.LiveTagsInfoComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LiveTagsInfoComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- LiveTagsInfoComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:35Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
