# LSVehicleMultiAuraHandlerComponent runtime API

- Module: LSVehicleMultiAuraHandlerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:34Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleMultiAuraHandlerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleMultiAuraHandlerComponent", 
    "absolute_import"
  ]
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent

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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent", 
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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent", 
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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent", 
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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent", 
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

### LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent"
}

### LSVehicleMultiAuraHandlerComponent.LSVehicleMultiAuraHandlerComponent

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

- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleMultiAuraHandlerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleMultiAuraHandlerComponent.LSVehicleMultiAuraHandlerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:34Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
