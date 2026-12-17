# SMAbilitiesTrackerComponent runtime API

- Module: SMAbilitiesTrackerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:35Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SMAbilitiesTrackerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMAbilitiesTrackerComponent", 
    "absolute_import"
  ]
}

### SMAbilitiesTrackerComponent.DynamicScriptComponent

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

### SMAbilitiesTrackerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent", 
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

### SMAbilitiesTrackerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

### SMAbilitiesTrackerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

### SMAbilitiesTrackerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent", 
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

### SMAbilitiesTrackerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

### SMAbilitiesTrackerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent", 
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

### SMAbilitiesTrackerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent", 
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

### SMAbilitiesTrackerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

### SMAbilitiesTrackerComponent.SMAbilitiesTrackerComponent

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

- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesTrackerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesTrackerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesTrackerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesTrackerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesTrackerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesTrackerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesTrackerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesTrackerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesTrackerComponent.SMAbilitiesTrackerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:35Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
