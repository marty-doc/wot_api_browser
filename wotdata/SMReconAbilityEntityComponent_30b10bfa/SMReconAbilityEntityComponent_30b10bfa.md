# SMReconAbilityEntityComponent runtime API

- Module: SMReconAbilityEntityComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:37Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### SMReconAbilityEntityComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "SMReconAbilityEntityComponent", 
    "absolute_import", 
    "typing"
  ]
}

### SMReconAbilityEntityComponent.DynamicScriptComponent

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

### SMReconAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent", 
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

### SMReconAbilityEntityComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent", 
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

### SMReconAbilityEntityComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent", 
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

### SMReconAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent", 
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

### SMReconAbilityEntityComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### SMReconAbilityEntityComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onSMReconAbilitySpottedVehicles", 
    "onSMReconEntityCreated", 
    "set_spottedVehiclesIDs"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.set_spottedVehiclesIDs

- Kind: method
- Signature: (self, prevValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMReconAbilityEntityComponent.SMReconAbilityEntityComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevValues"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMReconAbilityEntityComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMReconAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMReconAbilityEntityComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMReconAbilityEntityComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMReconAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMReconAbilityEntityComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMReconAbilityEntityComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMReconAbilityEntityComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMReconAbilityEntityComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityEntityComponent.Event — DECLARES_METHOD → SMReconAbilityEntityComponent.Event.clear (Runtime class dictionary)
- SMReconAbilityEntityComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent — DECLARES_METHOD → SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.set_spottedVehiclesIDs (Runtime class dictionary)
- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityEntityComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:37Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
