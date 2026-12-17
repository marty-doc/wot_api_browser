# LSVehicleRepairComponent runtime API

- Module: LSVehicleRepairComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:34Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleRepairComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleRepairComponent", 
    "absolute_import"
  ]
}

### LSVehicleRepairComponent.DynamicScriptComponent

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

### LSVehicleRepairComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent", 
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

### LSVehicleRepairComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

### LSVehicleRepairComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

### LSVehicleRepairComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent", 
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

### LSVehicleRepairComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

### LSVehicleRepairComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent", 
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

### LSVehicleRepairComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent", 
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

### LSVehicleRepairComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

### LSVehicleRepairComponent.LSVehicleRepairComponent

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

- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleRepairComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleRepairComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleRepairComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleRepairComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleRepairComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleRepairComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleRepairComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleRepairComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleRepairComponent.LSVehicleRepairComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:34Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
