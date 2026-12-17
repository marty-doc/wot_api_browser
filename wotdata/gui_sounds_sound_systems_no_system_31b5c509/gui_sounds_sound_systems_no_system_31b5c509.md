# gui.sounds.sound_systems.no_system runtime API

- Module: gui.sounds.sound_systems.no_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:08Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.sounds.sound_systems.no_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NoSoundSystem", 
    "SoundSystemAbstract", 
    "SoundSystems"
  ]
}

### gui.sounds.sound_systems.no_system.NoSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.sounds.abstract.SoundSystemAbstract"
  ]
}

### gui.sounds.sound_systems.no_system.NoSoundSystem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.NoSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_systems/no_system.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sound_systems.no_system.SoundSystemAbstract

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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.disableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.enableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.getSystemSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.getUserSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.isMSR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.onEnvStart

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.onEnvStop

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.sendGlobalEvent

- Kind: method
- Signature: (self, eventName, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.setBassBoost

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.setSoundSystem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystemAbstract.setUserSpeakersPresetID

- Kind: method
- Signature: (self, presetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystemAbstract", 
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

### gui.sounds.sound_systems.no_system.SoundSystems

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

### gui.sounds.sound_systems.no_system.SoundSystems.getUserName

- Kind: method
- Signature: (cls, sysID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.no_system.SoundSystems", 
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

- gui.sounds.sound_systems.no_system.NoSoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.no_system.NoSoundSystem.getID (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.NoSoundSystem — INHERITS → gui.sounds.abstract.SoundSystemAbstract (Runtime class __bases__)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.fini (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.getID (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.init (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.isMSR (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.setBassBoost (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.setSoundSystem (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystemAbstract.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystemAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.no_system.SoundSystems — DECLARES_METHOD → gui.sounds.sound_systems.no_system.SoundSystems.getUserName (Runtime class dictionary)
- gui.sounds.sound_systems.no_system.SoundSystems — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:08Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
