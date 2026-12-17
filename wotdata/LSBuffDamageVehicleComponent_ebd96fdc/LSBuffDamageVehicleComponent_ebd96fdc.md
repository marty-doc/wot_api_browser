# LSBuffDamageVehicleComponent runtime API

- Module: LSBuffDamageVehicleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffDamageVehicleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffDamageVehicleComponent", 
    "absolute_import"
  ]
}

### LSBuffDamageVehicleComponent.DynamicScriptComponent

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

### LSBuffDamageVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent", 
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

### LSBuffDamageVehicleComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent"
}

### LSBuffDamageVehicleComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent"
}

### LSBuffDamageVehicleComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent", 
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

### LSBuffDamageVehicleComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent"
}

### LSBuffDamageVehicleComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent", 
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

### LSBuffDamageVehicleComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent", 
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

### LSBuffDamageVehicleComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDamageVehicleComponent.DynamicScriptComponent"
}

### LSBuffDamageVehicleComponent.LSBuffDamageVehicleComponent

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

- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageVehicleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageVehicleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDamageVehicleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageVehicleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageVehicleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageVehicleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDamageVehicleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDamageVehicleComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDamageVehicleComponent.LSBuffDamageVehicleComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
