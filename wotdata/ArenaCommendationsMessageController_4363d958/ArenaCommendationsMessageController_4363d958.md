# ArenaCommendationsMessageController runtime API

- Module: ArenaCommendationsMessageController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### ArenaCommendationsMessageController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ArenaCommendationsMessageController", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### ArenaCommendationsMessageController.ArenaCommendationsMessageController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### ArenaCommendationsMessageController.DynamicScriptComponent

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

### ArenaCommendationsMessageController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent", 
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

### ArenaCommendationsMessageController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent", 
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

### ArenaCommendationsMessageController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent", 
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

### ArenaCommendationsMessageController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent", 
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

### ArenaCommendationsMessageController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaCommendationsMessageController.ArenaCommendationsMessageController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_METHOD → ArenaCommendationsMessageController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_METHOD → ArenaCommendationsMessageController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_METHOD → ArenaCommendationsMessageController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_METHOD → ArenaCommendationsMessageController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_PROPERTY → ArenaCommendationsMessageController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_PROPERTY → ArenaCommendationsMessageController.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_PROPERTY → ArenaCommendationsMessageController.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent — DECLARES_PROPERTY → ArenaCommendationsMessageController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
