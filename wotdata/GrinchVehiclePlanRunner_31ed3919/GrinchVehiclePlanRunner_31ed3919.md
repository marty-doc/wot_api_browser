# GrinchVehiclePlanRunner runtime API

- Module: GrinchVehiclePlanRunner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:35Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchVehiclePlanRunner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchVehiclePlanRunner", 
    "absolute_import"
  ]
}

### GrinchVehiclePlanRunner.DynamicScriptComponent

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

### GrinchVehiclePlanRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent", 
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

### GrinchVehiclePlanRunner.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

### GrinchVehiclePlanRunner.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

### GrinchVehiclePlanRunner.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent", 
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

### GrinchVehiclePlanRunner.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

### GrinchVehiclePlanRunner.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent", 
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

### GrinchVehiclePlanRunner.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent", 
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

### GrinchVehiclePlanRunner.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

### GrinchVehiclePlanRunner.GrinchVehiclePlanRunner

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

- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_METHOD → GrinchVehiclePlanRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_METHOD → GrinchVehiclePlanRunner.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_METHOD → GrinchVehiclePlanRunner.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_METHOD → GrinchVehiclePlanRunner.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehiclePlanRunner.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehiclePlanRunner.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehiclePlanRunner.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehiclePlanRunner.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehiclePlanRunner.GrinchVehiclePlanRunner — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:35Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
