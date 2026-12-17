# GrinchRefCounterComponent runtime API

- Module: GrinchRefCounterComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:34Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchRefCounterComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchRefCounterComponent", 
    "absolute_import"
  ]
}

### GrinchRefCounterComponent.DynamicScriptComponent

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

### GrinchRefCounterComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent", 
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

### GrinchRefCounterComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

### GrinchRefCounterComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

### GrinchRefCounterComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent", 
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

### GrinchRefCounterComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

### GrinchRefCounterComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent", 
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

### GrinchRefCounterComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent", 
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

### GrinchRefCounterComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

### GrinchRefCounterComponent.GrinchRefCounterComponent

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

- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchRefCounterComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchRefCounterComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchRefCounterComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchRefCounterComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRefCounterComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRefCounterComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRefCounterComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchRefCounterComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchRefCounterComponent.GrinchRefCounterComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:34Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
