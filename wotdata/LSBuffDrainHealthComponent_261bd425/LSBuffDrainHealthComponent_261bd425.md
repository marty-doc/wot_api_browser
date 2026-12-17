# LSBuffDrainHealthComponent runtime API

- Module: LSBuffDrainHealthComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffDrainHealthComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffDrainHealthComponent", 
    "absolute_import"
  ]
}

### LSBuffDrainHealthComponent.DynamicScriptComponent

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

### LSBuffDrainHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent", 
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

### LSBuffDrainHealthComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

### LSBuffDrainHealthComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

### LSBuffDrainHealthComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent", 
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

### LSBuffDrainHealthComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

### LSBuffDrainHealthComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent", 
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

### LSBuffDrainHealthComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent", 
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

### LSBuffDrainHealthComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

### LSBuffDrainHealthComponent.LSBuffDrainHealthComponent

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

- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDrainHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDrainHealthComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDrainHealthComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDrainHealthComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDrainHealthComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDrainHealthComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDrainHealthComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDrainHealthComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDrainHealthComponent.LSBuffDrainHealthComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
