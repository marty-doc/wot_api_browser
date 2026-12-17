# LSVehicleInstantShotComponent runtime API

- Module: LSVehicleInstantShotComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleInstantShotComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleInstantShotComponent", 
    "absolute_import"
  ]
}

### LSVehicleInstantShotComponent.DynamicScriptComponent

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

### LSVehicleInstantShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent", 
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

### LSVehicleInstantShotComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent"
}

### LSVehicleInstantShotComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent"
}

### LSVehicleInstantShotComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent", 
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

### LSVehicleInstantShotComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent"
}

### LSVehicleInstantShotComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent", 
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

### LSVehicleInstantShotComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent", 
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

### LSVehicleInstantShotComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInstantShotComponent.DynamicScriptComponent"
}

### LSVehicleInstantShotComponent.LSVehicleInstantShotComponent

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

- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleInstantShotComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleInstantShotComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleInstantShotComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleInstantShotComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleInstantShotComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleInstantShotComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleInstantShotComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleInstantShotComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleInstantShotComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleInstantShotComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleInstantShotComponent.LSVehicleInstantShotComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
