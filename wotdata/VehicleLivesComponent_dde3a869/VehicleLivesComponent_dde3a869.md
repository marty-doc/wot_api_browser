# VehicleLivesComponent runtime API

- Module: VehicleLivesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:32Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### VehicleLivesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleLivesComponent", 
    "absolute_import"
  ]
}

### VehicleLivesComponent.DynamicScriptComponent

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

### VehicleLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent", 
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

### VehicleLivesComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

### VehicleLivesComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

### VehicleLivesComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent", 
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

### VehicleLivesComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

### VehicleLivesComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent", 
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

### VehicleLivesComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent", 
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

### VehicleLivesComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

### VehicleLivesComponent.VehicleLivesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set_lives"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleLivesComponent.VehicleLivesComponent.set_lives

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleLivesComponent.VehicleLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleLivesComponent.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleLivesComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleLivesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleLivesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleLivesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleLivesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleLivesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleLivesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleLivesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleLivesComponent.VehicleLivesComponent — DECLARES_METHOD → VehicleLivesComponent.VehicleLivesComponent.set_lives (Runtime class dictionary)
- VehicleLivesComponent.VehicleLivesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:32Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
