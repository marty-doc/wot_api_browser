# LSArenaVehicleKillComponent runtime API

- Module: LSArenaVehicleKillComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:49Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSArenaVehicleKillComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSArenaVehicleKillComponent", 
    "absolute_import"
  ]
}

### LSArenaVehicleKillComponent.DynamicScriptComponent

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

### LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent", 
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

### LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent", 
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

### LSArenaVehicleKillComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent", 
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

### LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent", 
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

### LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

### LSArenaVehicleKillComponent.LSArenaVehicleKillComponent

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

- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaVehicleKillComponent.LSArenaVehicleKillComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:49Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
