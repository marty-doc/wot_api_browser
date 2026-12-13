# last_stand.gui.sounds.voiceovers runtime API

- Module: last_stand.gui.sounds.voiceovers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:42Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.voiceovers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 11, 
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
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

### last_stand.gui.sounds.voiceovers.LOG_VO

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.voiceovers.Voiceover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "last_stand.gui.sounds.voiceovers.Voiceover"
}

### last_stand.gui.sounds.voiceovers.getSoundNotifications

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.voiceovers.isSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.voiceovers.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.voiceovers.setSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:33:42Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 11 relationships.
