# GrinchDevelopmentHelper runtime API

- Module: GrinchDevelopmentHelper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:29Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchDevelopmentHelper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDevelopmentHelper", 
    "absolute_import"
  ]
}

### GrinchDevelopmentHelper.DynamicScriptComponent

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

### GrinchDevelopmentHelper.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent", 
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

### GrinchDevelopmentHelper.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent"
}

### GrinchDevelopmentHelper.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent"
}

### GrinchDevelopmentHelper.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent", 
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

### GrinchDevelopmentHelper.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent"
}

### GrinchDevelopmentHelper.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent", 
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

### GrinchDevelopmentHelper.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent", 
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

### GrinchDevelopmentHelper.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDevelopmentHelper.DynamicScriptComponent"
}

### GrinchDevelopmentHelper.GrinchDevelopmentHelper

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_METHOD → GrinchDevelopmentHelper.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_METHOD → GrinchDevelopmentHelper.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_METHOD → GrinchDevelopmentHelper.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_METHOD → GrinchDevelopmentHelper.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDevelopmentHelper.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDevelopmentHelper.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDevelopmentHelper.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDevelopmentHelper.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDevelopmentHelper.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDevelopmentHelper.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDevelopmentHelper.GrinchDevelopmentHelper — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
