# FLAvatarReservesComponent runtime API

- Module: FLAvatarReservesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:46Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### FLAvatarReservesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "FLAvatarReservesComponent", 
    "absolute_import"
  ]
}

### FLAvatarReservesComponent.DynamicScriptComponent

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

### FLAvatarReservesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent", 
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

### FLAvatarReservesComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

### FLAvatarReservesComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

### FLAvatarReservesComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent", 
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

### FLAvatarReservesComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

### FLAvatarReservesComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent", 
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

### FLAvatarReservesComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent", 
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

### FLAvatarReservesComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

### FLAvatarReservesComponent.FLAvatarReservesComponent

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

- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarReservesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarReservesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarReservesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarReservesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarReservesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarReservesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarReservesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarReservesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarReservesComponent.FLAvatarReservesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:46Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
