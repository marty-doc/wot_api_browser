# LSBuffPeriodicHealComponent runtime API

- Module: LSBuffPeriodicHealComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:06Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffPeriodicHealComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffPeriodicHealComponent", 
    "absolute_import"
  ]
}

### LSBuffPeriodicHealComponent.DynamicScriptComponent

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

### LSBuffPeriodicHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent", 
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

### LSBuffPeriodicHealComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

### LSBuffPeriodicHealComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

### LSBuffPeriodicHealComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent", 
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

### LSBuffPeriodicHealComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

### LSBuffPeriodicHealComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent", 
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

### LSBuffPeriodicHealComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent", 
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

### LSBuffPeriodicHealComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

### LSBuffPeriodicHealComponent.LSBuffPeriodicHealComponent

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

- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffPeriodicHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffPeriodicHealComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffPeriodicHealComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffPeriodicHealComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffPeriodicHealComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffPeriodicHealComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffPeriodicHealComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffPeriodicHealComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffPeriodicHealComponent.LSBuffPeriodicHealComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:06Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
