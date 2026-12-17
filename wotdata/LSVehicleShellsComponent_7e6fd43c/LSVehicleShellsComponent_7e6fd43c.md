# LSVehicleShellsComponent runtime API

- Module: LSVehicleShellsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:35Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSVehicleShellsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleShellsComponent", 
    "absolute_import"
  ]
}

### LSVehicleShellsComponent.DynamicScriptComponent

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

### LSVehicleShellsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent", 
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

### LSVehicleShellsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent"
}

### LSVehicleShellsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent"
}

### LSVehicleShellsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent", 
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

### LSVehicleShellsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent"
}

### LSVehicleShellsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent", 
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

### LSVehicleShellsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent", 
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

### LSVehicleShellsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleShellsComponent.DynamicScriptComponent"
}

### LSVehicleShellsComponent.LSVehicleShellsComponent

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

- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShellsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShellsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShellsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleShellsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShellsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShellsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShellsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleShellsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleShellsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleShellsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleShellsComponent.LSVehicleShellsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:35Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
