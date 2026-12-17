# LSVehicleDeathOnFall runtime API

- Module: LSVehicleDeathOnFall
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:26Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleDeathOnFall

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleDeathOnFall", 
    "absolute_import"
  ]
}

### LSVehicleDeathOnFall.DynamicScriptComponent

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

### LSVehicleDeathOnFall.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent", 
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

### LSVehicleDeathOnFall.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

### LSVehicleDeathOnFall.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

### LSVehicleDeathOnFall.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent", 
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

### LSVehicleDeathOnFall.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

### LSVehicleDeathOnFall.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent", 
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

### LSVehicleDeathOnFall.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent", 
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

### LSVehicleDeathOnFall.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

### LSVehicleDeathOnFall.LSVehicleDeathOnFall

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

- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDeathOnFall.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDeathOnFall.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDeathOnFall.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDeathOnFall.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDeathOnFall.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDeathOnFall.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDeathOnFall.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDeathOnFall.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDeathOnFall.LSVehicleDeathOnFall — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:26Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
