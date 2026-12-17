# LSBuffDamageResistsComponent runtime API

- Module: LSBuffDamageResistsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffDamageResistsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffDamageResistsComponent", 
    "absolute_import"
  ]
}

### LSBuffDamageResistsComponent.DynamicScriptComponent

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

### LSBuffDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent", 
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

### LSBuffDamageResistsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent"
}

### LSBuffDamageResistsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent"
}

### LSBuffDamageResistsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent", 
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

### LSBuffDamageResistsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent"
}

### LSBuffDamageResistsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent", 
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

### LSBuffDamageResistsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent", 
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

### LSBuffDamageResistsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageResistsComponent.DynamicScriptComponent"
}

### LSBuffDamageResistsComponent.LSBuffDamageResistsComponent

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

- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageResistsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageResistsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageResistsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageResistsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageResistsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageResistsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDamageResistsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageResistsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDamageResistsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDamageResistsComponent.LSBuffDamageResistsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
