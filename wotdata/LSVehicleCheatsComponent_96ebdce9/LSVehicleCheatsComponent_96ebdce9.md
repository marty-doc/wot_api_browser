# LSVehicleCheatsComponent runtime API

- Module: LSVehicleCheatsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:25Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleCheatsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleCheatsComponent", 
    "absolute_import"
  ]
}

### LSVehicleCheatsComponent.DynamicScriptComponent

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

### LSVehicleCheatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent", 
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

### LSVehicleCheatsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent"
}

### LSVehicleCheatsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent"
}

### LSVehicleCheatsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent", 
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

### LSVehicleCheatsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent"
}

### LSVehicleCheatsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent", 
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

### LSVehicleCheatsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent", 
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

### LSVehicleCheatsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleCheatsComponent.DynamicScriptComponent"
}

### LSVehicleCheatsComponent.LSVehicleCheatsComponent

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

- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleCheatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleCheatsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleCheatsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleCheatsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleCheatsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleCheatsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleCheatsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleCheatsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleCheatsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleCheatsComponent.LSVehicleCheatsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:25Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
