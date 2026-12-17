# Autodestroy runtime API

- Module: Autodestroy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:39Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### Autodestroy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Autodestroy", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### Autodestroy.Autodestroy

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

### Autodestroy.DynamicScriptComponent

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

### Autodestroy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Autodestroy.DynamicScriptComponent", 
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

### Autodestroy.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

### Autodestroy.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

### Autodestroy.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Autodestroy.DynamicScriptComponent", 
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

### Autodestroy.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

### Autodestroy.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Autodestroy.DynamicScriptComponent", 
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

### Autodestroy.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Autodestroy.DynamicScriptComponent", 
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

### Autodestroy.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Autodestroy.Autodestroy — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- Autodestroy.DynamicScriptComponent — DECLARES_METHOD → Autodestroy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent — DECLARES_METHOD → Autodestroy.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent — DECLARES_METHOD → Autodestroy.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent — DECLARES_METHOD → Autodestroy.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent — DECLARES_PROPERTY → Autodestroy.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent — DECLARES_PROPERTY → Autodestroy.DynamicScriptComponent._isValid (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent — DECLARES_PROPERTY → Autodestroy.DynamicScriptComponent.keyName (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent — DECLARES_PROPERTY → Autodestroy.DynamicScriptComponent.spaceID (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:39Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
