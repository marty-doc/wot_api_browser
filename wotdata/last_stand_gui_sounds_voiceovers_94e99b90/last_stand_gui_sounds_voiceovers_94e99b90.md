# last_stand.gui.sounds.voiceovers runtime API

- Module: last_stand.gui.sounds.voiceovers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:00Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.voiceovers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "IDifficultyLevelController", 
    "LOG_VO", 
    "Voiceover", 
    "absolute_import", 
    "dependency", 
    "getSoundNotifications", 
    "isSoundPlayed", 
    "playSound", 
    "setSoundPlayed"
  ]
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.LOG_VO

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.sounds.voiceovers.Voiceover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_difficultyCtrl", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.voiceovers.Voiceover.play

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.Voiceover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/voiceovers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.getSoundNotifications

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.isSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "difficultyLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.voiceovers.setSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "difficultyLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 81, 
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

- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.sounds.voiceovers.Voiceover — DECLARES_METHOD → last_stand.gui.sounds.voiceovers.Voiceover.play (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.Voiceover — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.voiceovers — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.sounds.voiceovers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:00Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 11 relationships.
