# GrinchAbilityDamageTracker runtime API

- Module: GrinchAbilityDamageTracker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:24Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchAbilityDamageTracker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchAbilityDamageTracker", 
    "absolute_import"
  ]
}

### GrinchAbilityDamageTracker.DynamicScriptComponent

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

### GrinchAbilityDamageTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent", 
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

### GrinchAbilityDamageTracker.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

### GrinchAbilityDamageTracker.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

### GrinchAbilityDamageTracker.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent", 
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

### GrinchAbilityDamageTracker.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

### GrinchAbilityDamageTracker.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent", 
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

### GrinchAbilityDamageTracker.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent", 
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

### GrinchAbilityDamageTracker.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

### GrinchAbilityDamageTracker.GrinchAbilityDamageTracker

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

- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityDamageTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityDamageTracker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityDamageTracker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_METHOD → GrinchAbilityDamageTracker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityDamageTracker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityDamageTracker.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityDamageTracker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchAbilityDamageTracker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchAbilityDamageTracker.GrinchAbilityDamageTracker — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:24Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
