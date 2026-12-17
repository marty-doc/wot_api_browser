# VehicleRadarDetection runtime API

- Module: VehicleRadarDetection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:32Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### VehicleRadarDetection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleRadarDetection", 
    "absolute_import"
  ]
}

### VehicleRadarDetection.DynamicScriptComponent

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

### VehicleRadarDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent", 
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

### VehicleRadarDetection.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

### VehicleRadarDetection.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

### VehicleRadarDetection.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent", 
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

### VehicleRadarDetection.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

### VehicleRadarDetection.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent", 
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

### VehicleRadarDetection.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent", 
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

### VehicleRadarDetection.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

### VehicleRadarDetection.VehicleRadarDetection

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

- VehicleRadarDetection.DynamicScriptComponent — DECLARES_METHOD → VehicleRadarDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_METHOD → VehicleRadarDetection.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_METHOD → VehicleRadarDetection.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_METHOD → VehicleRadarDetection.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRadarDetection.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRadarDetection.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRadarDetection.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRadarDetection.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRadarDetection.VehicleRadarDetection — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:32Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
