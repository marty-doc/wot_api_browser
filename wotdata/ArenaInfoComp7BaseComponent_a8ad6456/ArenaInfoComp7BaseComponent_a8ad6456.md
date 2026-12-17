# ArenaInfoComp7BaseComponent runtime API

- Module: ArenaInfoComp7BaseComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### ArenaInfoComp7BaseComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent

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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent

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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent", 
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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent", 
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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent", 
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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent", 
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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoComp7BaseComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoComp7BaseComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoComp7BaseComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoComp7BaseComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoComp7BaseComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoComp7BaseComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoComp7BaseComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
