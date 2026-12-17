# last_stand.skeletons.difficulty_level_controller runtime API

- Module: last_stand.skeletons.difficulty_level_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:11Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### last_stand.skeletons.difficulty_level_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IDifficultyLevelController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController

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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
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

### last_stand.skeletons.difficulty_level_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.skeletons.difficulty_level_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 116, 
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

- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.difficulty_level_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:11Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
