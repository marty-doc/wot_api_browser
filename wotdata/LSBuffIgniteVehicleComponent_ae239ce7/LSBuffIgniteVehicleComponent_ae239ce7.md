# LSBuffIgniteVehicleComponent runtime API

- Module: LSBuffIgniteVehicleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:58Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffIgniteVehicleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffIgniteVehicleComponent", 
    "absolute_import"
  ]
}

### LSBuffIgniteVehicleComponent.DynamicScriptComponent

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

### LSBuffIgniteVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent", 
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

### LSBuffIgniteVehicleComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent"
}

### LSBuffIgniteVehicleComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent"
}

### LSBuffIgniteVehicleComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent", 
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

### LSBuffIgniteVehicleComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent"
}

### LSBuffIgniteVehicleComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent", 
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

### LSBuffIgniteVehicleComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent", 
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

### LSBuffIgniteVehicleComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffIgniteVehicleComponent.DynamicScriptComponent"
}

### LSBuffIgniteVehicleComponent.LSBuffIgniteVehicleComponent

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

- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffIgniteVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffIgniteVehicleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffIgniteVehicleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffIgniteVehicleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffIgniteVehicleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffIgniteVehicleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffIgniteVehicleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffIgniteVehicleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffIgniteVehicleComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffIgniteVehicleComponent.LSBuffIgniteVehicleComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:58Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
