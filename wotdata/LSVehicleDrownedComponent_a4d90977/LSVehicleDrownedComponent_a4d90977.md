# LSVehicleDrownedComponent runtime API

- Module: LSVehicleDrownedComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleDrownedComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleDrownedComponent", 
    "absolute_import"
  ]
}

### LSVehicleDrownedComponent.DynamicScriptComponent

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

### LSVehicleDrownedComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent", 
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

### LSVehicleDrownedComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent"
}

### LSVehicleDrownedComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent"
}

### LSVehicleDrownedComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent", 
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

### LSVehicleDrownedComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent"
}

### LSVehicleDrownedComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent", 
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

### LSVehicleDrownedComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent", 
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

### LSVehicleDrownedComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDrownedComponent.DynamicScriptComponent"
}

### LSVehicleDrownedComponent.LSVehicleDrownedComponent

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

- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDrownedComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDrownedComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDrownedComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDrownedComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDrownedComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDrownedComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDrownedComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleDrownedComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDrownedComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleDrownedComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDrownedComponent.LSVehicleDrownedComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
