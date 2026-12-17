# VehicleComp7LightComponent runtime API

- Module: VehicleComp7LightComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### VehicleComp7LightComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleComp7LightComponent", 
    "absolute_import"
  ]
}

### VehicleComp7LightComponent.DynamicScriptComponent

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

### VehicleComp7LightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent", 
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

### VehicleComp7LightComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent"
}

### VehicleComp7LightComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent"
}

### VehicleComp7LightComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent", 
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

### VehicleComp7LightComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent"
}

### VehicleComp7LightComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent", 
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

### VehicleComp7LightComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent", 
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

### VehicleComp7LightComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7LightComponent.DynamicScriptComponent"
}

### VehicleComp7LightComponent.VehicleComp7LightComponent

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

- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleComp7LightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleComp7LightComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleComp7LightComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleComp7LightComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleComp7LightComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleComp7LightComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleComp7LightComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleComp7LightComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleComp7LightComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleComp7LightComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleComp7LightComponent.VehicleComp7LightComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
