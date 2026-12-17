# LSBuffInterruptibleComponent runtime API

- Module: LSBuffInterruptibleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:59Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffInterruptibleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffInterruptibleComponent", 
    "absolute_import"
  ]
}

### LSBuffInterruptibleComponent.DynamicScriptComponent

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

### LSBuffInterruptibleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent", 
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

### LSBuffInterruptibleComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

### LSBuffInterruptibleComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

### LSBuffInterruptibleComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent", 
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

### LSBuffInterruptibleComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

### LSBuffInterruptibleComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent", 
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

### LSBuffInterruptibleComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent", 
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

### LSBuffInterruptibleComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

### LSBuffInterruptibleComponent.LSBuffInterruptibleComponent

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

- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInterruptibleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInterruptibleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInterruptibleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffInterruptibleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInterruptibleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInterruptibleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInterruptibleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffInterruptibleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffInterruptibleComponent.LSBuffInterruptibleComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:59Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
