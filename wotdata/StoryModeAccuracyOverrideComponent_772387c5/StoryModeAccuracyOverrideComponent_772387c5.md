# StoryModeAccuracyOverrideComponent runtime API

- Module: StoryModeAccuracyOverrideComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### StoryModeAccuracyOverrideComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "StoryModeAccuracyOverrideComponent", 
    "absolute_import"
  ]
}

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent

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

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent", 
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

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent"
}

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent"
}

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent", 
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

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent"
}

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent", 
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

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent", 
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

### StoryModeAccuracyOverrideComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccuracyOverrideComponent.DynamicScriptComponent"
}

### StoryModeAccuracyOverrideComponent.StoryModeAccuracyOverrideComponent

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

- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeAccuracyOverrideComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeAccuracyOverrideComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeAccuracyOverrideComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeAccuracyOverrideComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeAccuracyOverrideComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeAccuracyOverrideComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeAccuracyOverrideComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeAccuracyOverrideComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeAccuracyOverrideComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeAccuracyOverrideComponent.StoryModeAccuracyOverrideComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
