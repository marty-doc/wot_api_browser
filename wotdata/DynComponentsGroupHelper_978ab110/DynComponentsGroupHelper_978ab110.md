# DynComponentsGroupHelper runtime API

- Module: DynComponentsGroupHelper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:25Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### DynComponentsGroupHelper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynComponentsGroupHelper", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### DynComponentsGroupHelper.DynComponentsGroupHelper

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

### DynComponentsGroupHelper.DynamicScriptComponent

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

### DynComponentsGroupHelper.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent", 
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

### DynComponentsGroupHelper.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent"
}

### DynComponentsGroupHelper.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent"
}

### DynComponentsGroupHelper.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent", 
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

### DynComponentsGroupHelper.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent"
}

### DynComponentsGroupHelper.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent", 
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

### DynComponentsGroupHelper.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent", 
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

### DynComponentsGroupHelper.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroupHelper.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DynComponentsGroupHelper.DynComponentsGroupHelper — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroupHelper.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroupHelper.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroupHelper.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroupHelper.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroupHelper.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroupHelper.DynamicScriptComponent._isValid (Runtime property descriptor)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroupHelper.DynamicScriptComponent.keyName (Runtime property descriptor)
- DynComponentsGroupHelper.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroupHelper.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DynComponentsGroupHelper.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:25Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
