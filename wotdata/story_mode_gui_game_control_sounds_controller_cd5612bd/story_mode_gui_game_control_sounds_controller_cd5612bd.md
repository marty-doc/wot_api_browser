# story_mode.gui.game_control.sounds_controller runtime API

- Module: story_mode.gui.game_control.sounds_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:01Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### story_mode.gui.game_control.sounds_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DefaultAmbience", 
    "DefaultMusic", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "SoundGroups", 
    "SoundsController", 
    "WWISE", 
    "absolute_import", 
    "enum", 
    "typing"
  ]
}

### story_mode.gui.game_control.sounds_controller.DefaultAmbience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.game_control.sounds_controller.DefaultMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.game_control.sounds_controller.GAMEMODE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.sounds_controller.GAMEMODE_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.sounds_controller.SoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SoundsController__startSound", 
    "_startAmbience", 
    "_startMusic", 
    "setStateIfProvided", 
    "startBattleMusic", 
    "startMusicAndAmbience", 
    "stopBattleMusic", 
    "stopMusicAndAmbience", 
    "stopSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.sounds_controller.SoundsController._SoundsController__startSound

- Kind: method
- Signature: (self, currentSound, newSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentSound", 
      "newSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController._startAmbience

- Kind: method
- Signature: (self, ambience)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ambience"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController._startMusic

- Kind: method
- Signature: (self, music)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "music"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.setStateIfProvided

- Kind: method
- Signature: (group=, state=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "group", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.startBattleMusic

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.startMusicAndAmbience

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.stopBattleMusic

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.stopMusicAndAmbience

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.sounds_controller.SoundsController.stopSound

- Kind: method
- Signature: (sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 76, 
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

- story_mode.gui.game_control.sounds_controller.DefaultAmbience — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultAmbience — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultMusic — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultMusic — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController._SoundsController__startSound (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController._startAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController._startMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.setStateIfProvided (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.startMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.stopMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.sounds_controller.SoundsController.stopSound (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller — IMPORTS → WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller — IMPORTS → enum (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:01Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 18 relationships.
