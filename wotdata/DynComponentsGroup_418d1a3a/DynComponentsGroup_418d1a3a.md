# DynComponentsGroup runtime API

- Module: DynComponentsGroup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:24Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### DynComponentsGroup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynComponentsGroup", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### DynComponentsGroup.DynComponentsGroup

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

### DynComponentsGroup.DynamicScriptComponent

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

### DynComponentsGroup.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroup.DynamicScriptComponent", 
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

### DynComponentsGroup.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroup.DynamicScriptComponent"
}

### DynComponentsGroup.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroup.DynamicScriptComponent"
}

### DynComponentsGroup.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroup.DynamicScriptComponent", 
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

### DynComponentsGroup.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroup.DynamicScriptComponent"
}

### DynComponentsGroup.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroup.DynamicScriptComponent", 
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

### DynComponentsGroup.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DynComponentsGroup.DynamicScriptComponent", 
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

### DynComponentsGroup.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynComponentsGroup.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DynComponentsGroup.DynComponentsGroup — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroup.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroup.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroup.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_METHOD → DynComponentsGroup.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroup.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroup.DynamicScriptComponent._isValid (Runtime property descriptor)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroup.DynamicScriptComponent.keyName (Runtime property descriptor)
- DynComponentsGroup.DynamicScriptComponent — DECLARES_PROPERTY → DynComponentsGroup.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DynComponentsGroup.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:24Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
