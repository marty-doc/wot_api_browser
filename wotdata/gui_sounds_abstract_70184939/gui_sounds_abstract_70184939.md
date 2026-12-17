# gui.sounds.abstract runtime API

- Module: gui.sounds.abstract
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:04Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.sounds.abstract

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SPEAKERS_CONFIG", 
    "SoundSystemAbstract", 
    "SoundSystems"
  ]
}

### gui.sounds.abstract.SPEAKERS_CONFIG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AUTO_DETECTION", 
    "RANGE", 
    "SPEAKER_SETUP_2_0", 
    "SPEAKER_SETUP_5_1", 
    "SPEAKER_SETUP_7_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.abstract.SoundSystemAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "disableDynamicPreset", 
    "enableDynamicPreset", 
    "fini", 
    "getID", 
    "getSystemSpeakersPresetID", 
    "getUserSpeakersPresetID", 
    "init", 
    "isMSR", 
    "onEnvStart", 
    "onEnvStop", 
    "sendGlobalEvent", 
    "setBassBoost", 
    "setSoundSystem", 
    "setUserSpeakersPresetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.abstract.SoundSystemAbstract.disableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.enableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.getSystemSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.getUserSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.isMSR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.onEnvStart

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "environment"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.onEnvStop

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "environment"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.sendGlobalEvent

- Kind: method
- Signature: (self, eventName, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.sounds.abstract.SoundSystemAbstract.setBassBoost

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.setSoundSystem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystemAbstract.setUserSpeakersPresetID

- Kind: method
- Signature: (self, presetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystemAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/abstract.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.abstract.SoundSystems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "UNKNOWN", 
    "WWISE", 
    "getUserName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.abstract.SoundSystems.getUserName

- Kind: method
- Signature: (cls, sysID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.abstract.SoundSystems", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "sysID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_constants.py", 
    "first_line": 28, 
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

- gui.sounds.abstract.SPEAKERS_CONFIG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.fini (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.getID (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.init (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.isMSR (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.onEnvStart (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.onEnvStop (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.setBassBoost (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.setSoundSystem (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.abstract.SoundSystemAbstract.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.abstract.SoundSystemAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.abstract.SoundSystems — DECLARES_METHOD → gui.sounds.abstract.SoundSystems.getUserName (Runtime class dictionary)
- gui.sounds.abstract.SoundSystems — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:04Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
