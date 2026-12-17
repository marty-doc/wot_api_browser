# EnemyVehiclesController runtime API

- Module: EnemyVehiclesController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### EnemyVehiclesController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EnemyVehiclesController", 
    "absolute_import"
  ]
}

### EnemyVehiclesController.DynamicScriptComponent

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

### EnemyVehiclesController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent", 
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

### EnemyVehiclesController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent", 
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

### EnemyVehiclesController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent", 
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

### EnemyVehiclesController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent", 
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

### EnemyVehiclesController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.EnemyVehiclesController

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

- EnemyVehiclesController.DynamicScriptComponent — DECLARES_METHOD → EnemyVehiclesController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_METHOD → EnemyVehiclesController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_METHOD → EnemyVehiclesController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_METHOD → EnemyVehiclesController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_PROPERTY → EnemyVehiclesController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_PROPERTY → EnemyVehiclesController.DynamicScriptComponent._isValid (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_PROPERTY → EnemyVehiclesController.DynamicScriptComponent.keyName (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent — DECLARES_PROPERTY → EnemyVehiclesController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EnemyVehiclesController.EnemyVehiclesController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
