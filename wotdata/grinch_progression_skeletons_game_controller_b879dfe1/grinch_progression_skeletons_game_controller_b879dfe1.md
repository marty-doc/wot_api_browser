# grinch_progression.skeletons.game_controller runtime API

- Module: grinch_progression.skeletons.game_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:28Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### grinch_progression.skeletons.game_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IGrinchProgressionController", 
    "absolute_import", 
    "typing"
  ]
}

### grinch_progression.skeletons.game_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### grinch_progression.skeletons.game_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.fini (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.init (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onConnected (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onDisconnected (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onLobbyInited (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.skeletons.game_controller.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.skeletons.game_controller.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.skeletons.game_controller.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.skeletons.game_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:28Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
