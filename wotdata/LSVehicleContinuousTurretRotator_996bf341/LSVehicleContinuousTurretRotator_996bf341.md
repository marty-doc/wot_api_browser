# LSVehicleContinuousTurretRotator runtime API

- Module: LSVehicleContinuousTurretRotator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:25Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleContinuousTurretRotator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleContinuousTurretRotator", 
    "absolute_import"
  ]
}

### LSVehicleContinuousTurretRotator.DynamicScriptComponent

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

### LSVehicleContinuousTurretRotator.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent", 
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

### LSVehicleContinuousTurretRotator.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent"
}

### LSVehicleContinuousTurretRotator.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent"
}

### LSVehicleContinuousTurretRotator.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent", 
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

### LSVehicleContinuousTurretRotator.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent"
}

### LSVehicleContinuousTurretRotator.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent", 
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

### LSVehicleContinuousTurretRotator.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent", 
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

### LSVehicleContinuousTurretRotator.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleContinuousTurretRotator.DynamicScriptComponent"
}

### LSVehicleContinuousTurretRotator.LSVehicleContinuousTurretRotator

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

- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_METHOD → LSVehicleContinuousTurretRotator.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_METHOD → LSVehicleContinuousTurretRotator.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_METHOD → LSVehicleContinuousTurretRotator.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_METHOD → LSVehicleContinuousTurretRotator.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleContinuousTurretRotator.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleContinuousTurretRotator.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleContinuousTurretRotator.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleContinuousTurretRotator.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleContinuousTurretRotator.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleContinuousTurretRotator.LSVehicleContinuousTurretRotator — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:25Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
