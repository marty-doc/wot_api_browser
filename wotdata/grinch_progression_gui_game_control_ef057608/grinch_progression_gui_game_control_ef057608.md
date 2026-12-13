# grinch_progression.gui.game_control runtime API

- Module: grinch_progression.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:19Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### grinch_progression.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchProgressionController", 
    "GrinchSoundController", 
    "absolute_import", 
    "grinch_progression_controller", 
    "registerGameControllers", 
    "registerGrinchProgressionGameControllers"
  ]
}

### grinch_progression.gui.game_control.GrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_GrinchProgressionController__anyChapterAvailable", 
    "_GrinchProgressionController__eventsCache", 
    "_GrinchProgressionController__getCurrentSeasonData", 
    "_GrinchProgressionController__grinchCtrl", 
    "_GrinchProgressionController__itemsCache", 
    "_GrinchProgressionController__lobbyContext", 
    "_GrinchProgressionController__onClientUpdated", 
    "_GrinchProgressionController__onServerSettingsChange", 
    "_GrinchProgressionController__onUpdatePrimeTime", 
    "_GrinchProgressionController__resetCompletedQuests", 
    "_GrinchProgressionController__setUpdateTimer", 
    "_GrinchProgressionController__systemMessages", 
    "_GrinchProgressionController__updateGrinchConfig", 
    "claimReward", 
    "enoughForClaimReward", 
    "fini", 
    "getActiveChapters", 
    "getChapterDates", 
    "getClaimStats", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentChapterData", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getMaxPointsForCurChapter", 
    "getNumberOfClaimableRewards", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isAnyRewardAvailable", 
    "isEnabled", 
    "isPostProgression", 
    "isStepClaimed", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "showClaimableRewards", 
    "token"
  ], 
  "bases": [
    "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
  ]
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__setUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.claimReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getActiveChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getClaimStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getMaxPointsForCurChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getNumberOfClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.isAnyRewardAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.isPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.onLobbyInited

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.showClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

### grinch_progression.gui.game_control.GrinchSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onAccountBecomePlayer"
  ], 
  "bases": [
    "grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController"
  ]
}

### grinch_progression.gui.game_control.GrinchSoundController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.GrinchSoundController"
}

### grinch_progression.gui.game_control.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.game_control.registerGrinchProgressionGameControllers

- Kind: function
- Signature: ()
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

- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onClientUpdated (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__setUpdateTimer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.claimReward (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getActiveChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getClaimStats (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapterData (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getMaxPointsForCurChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getNumberOfClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.isAnyRewardAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.isPostProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.onLobbyInited (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchProgressionController.showClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.GrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.GrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.GrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController — INHERITS → grinch_progression.skeletons.game_controller.IGrinchProgressionController (Runtime class __bases__)
- grinch_progression.gui.game_control.GrinchSoundController — DECLARES_METHOD → grinch_progression.gui.game_control.GrinchSoundController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchSoundController — INHERITS → grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController (Runtime class __bases__)
- grinch_progression.gui.game_control — IMPORTS → grinch_progression.gui.game_control.grinch_progression_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:19Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 51 relationships.
