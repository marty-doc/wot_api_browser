# LSVehicleShotChargerComponent runtime API

- Module: LSVehicleShotChargerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleShotChargerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleShotChargerComponent", 
    "absolute_import"
  ]
}

### LSVehicleShotChargerComponent.DynamicScriptComponent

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

### LSVehicleShotChargerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent", 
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

### LSVehicleShotChargerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent"
}

### LSVehicleShotChargerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent"
}

### LSVehicleShotChargerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent", 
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

### LSVehicleShotChargerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent"
}

### LSVehicleShotChargerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent", 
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

### LSVehicleShotChargerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent", 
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

### LSVehicleShotChargerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShotChargerComponent.DynamicScriptComponent"
}

### LSVehicleShotChargerComponent.LSVehicleShotChargerComponent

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

- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShotChargerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShotChargerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShotChargerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShotChargerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShotChargerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShotChargerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShotChargerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleShotChargerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShotChargerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleShotChargerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleShotChargerComponent.LSVehicleShotChargerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
