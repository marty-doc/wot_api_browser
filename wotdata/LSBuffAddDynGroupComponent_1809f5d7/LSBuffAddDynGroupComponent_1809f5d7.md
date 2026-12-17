# LSBuffAddDynGroupComponent runtime API

- Module: LSBuffAddDynGroupComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:51Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffAddDynGroupComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddDynGroupComponent", 
    "absolute_import"
  ]
}

### LSBuffAddDynGroupComponent.DynamicScriptComponent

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

### LSBuffAddDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupComponent.LSBuffAddDynGroupComponent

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

- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddDynGroupComponent.LSBuffAddDynGroupComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:51Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
