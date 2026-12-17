# GrinchDeploy runtime API

- Module: GrinchDeploy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchDeploy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDeploy", 
    "absolute_import"
  ]
}

### GrinchDeploy.DynamicScriptComponent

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

### GrinchDeploy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDeploy.DynamicScriptComponent", 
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

### GrinchDeploy.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

### GrinchDeploy.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

### GrinchDeploy.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDeploy.DynamicScriptComponent", 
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

### GrinchDeploy.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

### GrinchDeploy.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDeploy.DynamicScriptComponent", 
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

### GrinchDeploy.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDeploy.DynamicScriptComponent", 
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

### GrinchDeploy.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

### GrinchDeploy.GrinchDeploy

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

- GrinchDeploy.DynamicScriptComponent — DECLARES_METHOD → GrinchDeploy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent — DECLARES_METHOD → GrinchDeploy.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent — DECLARES_METHOD → GrinchDeploy.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent — DECLARES_METHOD → GrinchDeploy.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDeploy.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDeploy.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDeploy.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDeploy.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDeploy.GrinchDeploy — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
