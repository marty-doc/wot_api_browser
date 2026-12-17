# LSVehicleAIComponent runtime API

- Module: LSVehicleAIComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:22Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleAIComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleAIComponent", 
    "absolute_import"
  ]
}

### LSVehicleAIComponent.DynamicScriptComponent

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

### LSVehicleAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent", 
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

### LSVehicleAIComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

### LSVehicleAIComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

### LSVehicleAIComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent", 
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

### LSVehicleAIComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

### LSVehicleAIComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent", 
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

### LSVehicleAIComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent", 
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

### LSVehicleAIComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

### LSVehicleAIComponent.LSVehicleAIComponent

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

- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleAIComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleAIComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleAIComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleAIComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleAIComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleAIComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleAIComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleAIComponent.LSVehicleAIComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:22Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
