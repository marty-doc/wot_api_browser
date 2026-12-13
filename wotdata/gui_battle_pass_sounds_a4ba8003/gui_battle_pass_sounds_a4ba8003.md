# gui.battle_pass.sounds runtime API

- Module: gui.battle_pass.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:27Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### gui.battle_pass.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTIVATE_CHAPTER_SOUND_SPACE", 
    "BATTLE_PASS_SOUND_SPACE", 
    "BATTLE_PASS_TASKS_SOUND_SPACE", 
    "BattlePassSounds", 
    "BattlePassStates", 
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "IBattlePassController", 
    "R", 
    "States", 
    "StatesGroup", 
    "WWISE", 
    "_getSound", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getBattlePassEnterSound", 
    "getBattlePassExitSound", 
    "getBattlePassExtraEnterSound", 
    "getBattlePassExtraExitSound", 
    "logging", 
    "replace_none_kwargs", 
    "switchBattlePassSoundFilter", 
    "switchOverlaySoundFilter"
  ]
}

### gui.battle_pass.sounds.ACTIVATE_CHAPTER_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.BATTLE_PASS_SOUND_SPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.sounds.BATTLE_PASS_TASKS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.BattlePassSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CONFIRM_BUY", 
    "HOLIDAY_REWARD_SCREEN", 
    "HOLIDAY_TASKS_ENTER", 
    "HOLIDAY_TASKS_EXIT", 
    "HOLIDAY_VOICEOVER_STOP", 
    "REGULAR_VOICEOVER_STOP", 
    "REWARD_SCREEN", 
    "SPECIAL_TASKS_ENTER", 
    "SPECIAL_TASKS_EXIT", 
    "TANK_POINTS_CAP", 
    "TASKS_ENTER", 
    "TASKS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "VIDEO_STOP", 
    "VOICEOVER_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.sounds.BattlePassStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_PASS_PLACE_STATE", 
    "BATTLE_PASS_PLACE_STATE_OFF", 
    "BATTLE_PASS_PLACE_STATE_ON", 
    "DIALOG_STATE", 
    "DIALOG_STATE_OFF", 
    "DIALOG_STATE_ON", 
    "HANGAR_PLACE_STATE", 
    "HANGAR_PLACE_STATE_TASKS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.sounds.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

### gui.battle_pass.sounds.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_pass.sounds.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

### gui.battle_pass.sounds.States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.sounds.StatesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.sounds._getSound

- Kind: function
- Signature: (soundNameTemplate, soundID, defaultSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_pass.sounds.getBattlePassEnterSound

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds.getBattlePassExitSound

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds.getBattlePassExtraEnterSound

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds.getBattlePassExtraExitSound

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.sounds.switchBattlePassSoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.sounds.switchOverlaySoundFilter

- Kind: function
- Signature: (on=True)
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

- gui.battle_pass.sounds.BattlePassSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds.BattlePassStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.battle_pass.sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.battle_pass.sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.battle_pass.sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.battle_pass.sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — DECLARES_METHOD → gui.battle_pass.sounds.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.sounds.StatesGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds.States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.sounds — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.sounds — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.battle_pass.sounds — IMPORTS → WWISE (Runtime module namespace reference)
- gui.battle_pass.sounds — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.sounds — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:27Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 132 relationships.
