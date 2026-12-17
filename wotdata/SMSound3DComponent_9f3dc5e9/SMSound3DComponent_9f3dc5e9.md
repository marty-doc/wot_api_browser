# SMSound3DComponent runtime API

- Module: SMSound3DComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:38Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### SMSound3DComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SMSound3DComponent", 
    "SMSound3DObjectComponent", 
    "SMSoundAbstractComponent", 
    "absolute_import", 
    "typing"
  ]
}

### SMSound3DComponent.SMSound3DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_play", 
    "soundObject"
  ], 
  "bases": [
    "SMSoundAbstractComponent.SMSoundAbstractComponent"
  ]
}

### SMSound3DComponent.SMSound3DComponent._play

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSound3DComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSound3DComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSound3DComponent.soundObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DComponent.SMSound3DComponent"
}

### SMSound3DComponent.SMSound3DObjectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SOUND_OBJ_NAME_PATTERN", 
    "onDestroy", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMSound3DComponent.SMSound3DObjectComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSound3DObjectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSound3DObjectComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSound3DObjectComponent.soundObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DComponent.SMSound3DObjectComponent"
}

### SMSound3DComponent.SMSoundAbstractComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_isPlayerVehicle", 
    "_needToPlay", 
    "_onAvatarReady", 
    "_play", 
    "_playSound", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMSound3DComponent.SMSoundAbstractComponent._isPlayerVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSoundAbstractComponent._needToPlay

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSoundAbstractComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSoundAbstractComponent._play

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSoundAbstractComponent._playSound

- Kind: method
- Signature: (self, playTo, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playTo", 
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSound3DComponent.SMSoundAbstractComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSoundAbstractComponent.py", 
    "first_line": 36, 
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

- SMSound3DComponent.SMSound3DComponent — DECLARES_METHOD → SMSound3DComponent.SMSound3DComponent._play (Runtime class dictionary)
- SMSound3DComponent.SMSound3DComponent — DECLARES_PROPERTY → SMSound3DComponent.SMSound3DComponent.soundObject (Runtime property descriptor)
- SMSound3DComponent.SMSound3DComponent — INHERITS → SMSoundAbstractComponent.SMSoundAbstractComponent (Runtime class __bases__)
- SMSound3DComponent.SMSound3DObjectComponent — DECLARES_METHOD → SMSound3DComponent.SMSound3DObjectComponent.onDestroy (Runtime class dictionary)
- SMSound3DComponent.SMSound3DObjectComponent — DECLARES_PROPERTY → SMSound3DComponent.SMSound3DObjectComponent.soundObject (Runtime property descriptor)
- SMSound3DComponent.SMSound3DObjectComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent._isPlayerVehicle (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent._needToPlay (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent._onAvatarReady (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent._play (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent._playSound (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSound3DComponent.SMSoundAbstractComponent.onDestroy (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:38Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
