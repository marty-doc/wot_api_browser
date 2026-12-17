# LSBuffStunVehicleComponent runtime API

- Module: LSBuffStunVehicleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:12Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffStunVehicleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffStunVehicleComponent", 
    "absolute_import"
  ]
}

### LSBuffStunVehicleComponent.DynamicScriptComponent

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

### LSBuffStunVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent", 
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

### LSBuffStunVehicleComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

### LSBuffStunVehicleComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

### LSBuffStunVehicleComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent", 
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

### LSBuffStunVehicleComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

### LSBuffStunVehicleComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent", 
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

### LSBuffStunVehicleComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent", 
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

### LSBuffStunVehicleComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

### LSBuffStunVehicleComponent.LSBuffStunVehicleComponent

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

- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffStunVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffStunVehicleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffStunVehicleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffStunVehicleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffStunVehicleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffStunVehicleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffStunVehicleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffStunVehicleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffStunVehicleComponent.LSBuffStunVehicleComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:12Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
