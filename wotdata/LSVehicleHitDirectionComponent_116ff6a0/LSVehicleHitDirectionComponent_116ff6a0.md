# LSVehicleHitDirectionComponent runtime API

- Module: LSVehicleHitDirectionComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleHitDirectionComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleHitDirectionComponent", 
    "absolute_import"
  ]
}

### LSVehicleHitDirectionComponent.DynamicScriptComponent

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

### LSVehicleHitDirectionComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent", 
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

### LSVehicleHitDirectionComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent"
}

### LSVehicleHitDirectionComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent"
}

### LSVehicleHitDirectionComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent", 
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

### LSVehicleHitDirectionComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent"
}

### LSVehicleHitDirectionComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent", 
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

### LSVehicleHitDirectionComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent", 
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

### LSVehicleHitDirectionComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleHitDirectionComponent.DynamicScriptComponent"
}

### LSVehicleHitDirectionComponent.LSVehicleHitDirectionComponent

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

- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleHitDirectionComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleHitDirectionComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleHitDirectionComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleHitDirectionComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleHitDirectionComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleHitDirectionComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleHitDirectionComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleHitDirectionComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleHitDirectionComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleHitDirectionComponent.LSVehicleHitDirectionComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
