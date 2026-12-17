# StoryModeAvatarComponent runtime API

- Module: StoryModeAvatarComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:31Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### StoryModeAvatarComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Event", 
    "ScriptComponent", 
    "StoryModeAvatarComponent", 
    "absolute_import"
  ]
}

### StoryModeAvatarComponent.Event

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

### StoryModeAvatarComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.Event", 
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

### StoryModeAvatarComponent.ScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### StoryModeAvatarComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.ScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

### StoryModeAvatarComponent.ScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.ScriptComponent.onEnterWorld

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.ScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.StoryModeAvatarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkPositionForEquipment", 
    "onPositionValidChanged", 
    "onSMAbilityWrongPoint", 
    "set_isPositionValid", 
    "set_wrongApplicationPoint"
  ], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

### StoryModeAvatarComponent.StoryModeAvatarComponent.checkPositionForEquipment

- Kind: method
- Signature: (self, equipmentId, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipmentId", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeAvatarComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.StoryModeAvatarComponent.set_isPositionValid

- Kind: method
- Signature: (self, prevValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeAvatarComponent.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StoryModeAvatarComponent.StoryModeAvatarComponent.set_wrongApplicationPoint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeAvatarComponent.py", 
    "first_line": 12, 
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

- StoryModeAvatarComponent.Event — DECLARES_METHOD → StoryModeAvatarComponent.Event.clear (Runtime class dictionary)
- StoryModeAvatarComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_METHOD → StoryModeAvatarComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_METHOD → StoryModeAvatarComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_METHOD → StoryModeAvatarComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_METHOD → StoryModeAvatarComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_METHOD → StoryModeAvatarComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent — DECLARES_PROPERTY → StoryModeAvatarComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeAvatarComponent.ScriptComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- StoryModeAvatarComponent.StoryModeAvatarComponent — DECLARES_METHOD → StoryModeAvatarComponent.StoryModeAvatarComponent.checkPositionForEquipment (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent — DECLARES_METHOD → StoryModeAvatarComponent.StoryModeAvatarComponent.set_isPositionValid (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent — DECLARES_METHOD → StoryModeAvatarComponent.StoryModeAvatarComponent.set_wrongApplicationPoint (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent — INHERITS → script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:31Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
