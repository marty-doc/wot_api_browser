# GrinchAbilityKillTracker runtime API

- Module: GrinchAbilityKillTracker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:25Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchAbilityKillTracker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchAbilityKillTracker", 
    "absolute_import"
  ]
}

### GrinchAbilityKillTracker.DynamicScriptComponent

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

### GrinchAbilityKillTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent", 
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

### GrinchAbilityKillTracker.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

### GrinchAbilityKillTracker.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

### GrinchAbilityKillTracker.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent", 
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

### GrinchAbilityKillTracker.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

### GrinchAbilityKillTracker.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent", 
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

### GrinchAbilityKillTracker.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent", 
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

### GrinchAbilityKillTracker.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

### GrinchAbilityKillTracker.GrinchAbilityKillTracker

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

- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityKillTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityKillTracker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityKillTracker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityKillTracker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityKillTracker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityKillTracker.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityKillTracker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityKillTracker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchAbilityKillTracker.GrinchAbilityKillTracker — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:25Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
