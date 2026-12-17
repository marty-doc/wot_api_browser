# SMDistractionAbilityArenaInfoComponent runtime API

- Module: SMDistractionAbilityArenaInfoComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SMDistractionAbilityArenaInfoComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMDistractionAbilityArenaInfoComponent", 
    "absolute_import"
  ]
}

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent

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

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent", 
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

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent"
}

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent"
}

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent", 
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

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent"
}

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent", 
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

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent", 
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

### SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent"
}

### SMDistractionAbilityArenaInfoComponent.SMDistractionAbilityArenaInfoComponent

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

- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDistractionAbilityArenaInfoComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDistractionAbilityArenaInfoComponent.SMDistractionAbilityArenaInfoComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
