# VehicleFamiliar runtime API

- Module: VehicleFamiliar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:29Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### VehicleFamiliar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleFamiliar", 
    "absolute_import"
  ]
}

### VehicleFamiliar.DynamicScriptComponent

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

### VehicleFamiliar.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent", 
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

### VehicleFamiliar.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

### VehicleFamiliar.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

### VehicleFamiliar.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent", 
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

### VehicleFamiliar.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

### VehicleFamiliar.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent", 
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

### VehicleFamiliar.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent", 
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

### VehicleFamiliar.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

### VehicleFamiliar.VehicleFamiliar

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

- VehicleFamiliar.DynamicScriptComponent — DECLARES_METHOD → VehicleFamiliar.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_METHOD → VehicleFamiliar.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_METHOD → VehicleFamiliar.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_METHOD → VehicleFamiliar.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_PROPERTY → VehicleFamiliar.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_PROPERTY → VehicleFamiliar.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_PROPERTY → VehicleFamiliar.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent — DECLARES_PROPERTY → VehicleFamiliar.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleFamiliar.VehicleFamiliar — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
