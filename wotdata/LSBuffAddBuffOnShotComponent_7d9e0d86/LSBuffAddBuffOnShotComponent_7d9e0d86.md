# LSBuffAddBuffOnShotComponent runtime API

- Module: LSBuffAddBuffOnShotComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:50Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffAddBuffOnShotComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddBuffOnShotComponent", 
    "absolute_import"
  ]
}

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent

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

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent", 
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

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent", 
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

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent", 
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

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent", 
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

### LSBuffAddBuffOnShotComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddBuffOnShotComponent.DynamicScriptComponent"
}

### LSBuffAddBuffOnShotComponent.LSBuffAddBuffOnShotComponent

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

- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddBuffOnShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddBuffOnShotComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddBuffOnShotComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddBuffOnShotComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddBuffOnShotComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddBuffOnShotComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddBuffOnShotComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddBuffOnShotComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddBuffOnShotComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddBuffOnShotComponent.LSBuffAddBuffOnShotComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:50Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
