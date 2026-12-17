# GrinchInvaderComponent runtime API

- Module: GrinchInvaderComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchInvaderComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchInvaderComponent", 
    "absolute_import"
  ]
}

### GrinchInvaderComponent.DynamicScriptComponent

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

### GrinchInvaderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent", 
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

### GrinchInvaderComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

### GrinchInvaderComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

### GrinchInvaderComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent", 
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

### GrinchInvaderComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

### GrinchInvaderComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent", 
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

### GrinchInvaderComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent", 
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

### GrinchInvaderComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

### GrinchInvaderComponent.GrinchInvaderComponent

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

- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchInvaderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchInvaderComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchInvaderComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchInvaderComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchInvaderComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchInvaderComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchInvaderComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchInvaderComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchInvaderComponent.GrinchInvaderComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
