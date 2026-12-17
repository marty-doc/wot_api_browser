# DebuffController runtime API

- Module: DebuffController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:58Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### DebuffController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DebuffController", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### DebuffController.DebuffController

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

### DebuffController.DynamicScriptComponent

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

### DebuffController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebuffController.DynamicScriptComponent", 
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

### DebuffController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebuffController.DynamicScriptComponent", 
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

### DebuffController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebuffController.DynamicScriptComponent", 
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

### DebuffController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebuffController.DynamicScriptComponent", 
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

### DebuffController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DebuffController.DebuffController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DebuffController.DynamicScriptComponent — DECLARES_METHOD → DebuffController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DebuffController.DynamicScriptComponent — DECLARES_METHOD → DebuffController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DebuffController.DynamicScriptComponent — DECLARES_METHOD → DebuffController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DebuffController.DynamicScriptComponent — DECLARES_METHOD → DebuffController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DebuffController.DynamicScriptComponent — DECLARES_PROPERTY → DebuffController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DebuffController.DynamicScriptComponent — DECLARES_PROPERTY → DebuffController.DynamicScriptComponent._isValid (Runtime property descriptor)
- DebuffController.DynamicScriptComponent — DECLARES_PROPERTY → DebuffController.DynamicScriptComponent.keyName (Runtime property descriptor)
- DebuffController.DynamicScriptComponent — DECLARES_PROPERTY → DebuffController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DebuffController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:58Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
