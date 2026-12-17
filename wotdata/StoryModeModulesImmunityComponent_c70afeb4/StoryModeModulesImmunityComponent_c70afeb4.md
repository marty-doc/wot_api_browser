# StoryModeModulesImmunityComponent runtime API

- Module: StoryModeModulesImmunityComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### StoryModeModulesImmunityComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "StoryModeModulesImmunityComponent", 
    "absolute_import"
  ]
}

### StoryModeModulesImmunityComponent.DynamicScriptComponent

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

### StoryModeModulesImmunityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent", 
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

### StoryModeModulesImmunityComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

### StoryModeModulesImmunityComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

### StoryModeModulesImmunityComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent", 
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

### StoryModeModulesImmunityComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

### StoryModeModulesImmunityComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent", 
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

### StoryModeModulesImmunityComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent", 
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

### StoryModeModulesImmunityComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

### StoryModeModulesImmunityComponent.StoryModeModulesImmunityComponent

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

- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeModulesImmunityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeModulesImmunityComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeModulesImmunityComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_METHOD → StoryModeModulesImmunityComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeModulesImmunityComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeModulesImmunityComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeModulesImmunityComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — DECLARES_PROPERTY → StoryModeModulesImmunityComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeModulesImmunityComponent.StoryModeModulesImmunityComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
