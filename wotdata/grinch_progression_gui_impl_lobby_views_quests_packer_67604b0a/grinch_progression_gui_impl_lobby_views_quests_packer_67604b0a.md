# grinch_progression.gui.impl.lobby.views.quests_packer runtime API

- Module: grinch_progression.gui.impl.lobby.views.quests_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:56Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.views.quests_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BattleTokensBonus", 
    "GrinchDailyQuestUIDataPacker", 
    "GrinchPostBattleQuestUIDataPacker", 
    "GrinchRandomDailyQuestUIDataPacker", 
    "IGrinchProgressionController", 
    "MissionModel", 
    "PostBattleMissionModel", 
    "R", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "calculatePrize", 
    "constants", 
    "dependency", 
    "findFirstConditionModel", 
    "getEventUIDataPacker", 
    "getGrinchPostBattleUIDataPacker", 
    "getGrinchUIDataPacker", 
    "getRoleStr", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuest", 
    "logging", 
    "typing", 
    "vehicleRoleStrToModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_feedModel", 
    "_getFirstConditionModelFromQuestModel", 
    "_packModel", 
    "_packPrize", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._feedModel

- Kind: method
- Signature: (self, model, postbattleConditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (cls, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, cardModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packPrize

- Kind: method
- Signature: (self, cardModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_feedModel", 
    "pack"
  ], 
  "bases": [
    "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker._feedModel

- Kind: method
- Signature: (self, model, postbattleConditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_feedModel"
  ], 
  "bases": [
    "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker._feedModel

- Kind: method
- Signature: (self, model, postbattleConditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController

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

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescription", 
    "getIsEventMission", 
    "getPrecondition", 
    "getPrize", 
    "getQuestId", 
    "getRole", 
    "getTarget", 
    "setCurrent", 
    "setDescription", 
    "setIsEventMission", 
    "setPrecondition", 
    "setPrize", 
    "setQuestId", 
    "setRole", 
    "setTarget"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getIsEventMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrecondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getQuestId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setIsEventMission

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrecondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setQuestId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setTarget

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getPrize", 
    "getTitle", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setPrize", 
    "setTitle", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getPrize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setPrize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

### grinch_progression.gui.impl.lobby.views.quests_packer._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch_progression.gui.impl.lobby.views.quests_packer.calculatePrize

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.getEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.getGrinchPostBattleUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.getGrinchUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.getRoleStr

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.isGrinchWeekendQuestID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.isSpecialQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.views.quests_packer.vehicleRoleStrToModel

- Kind: function
- Signature: (roleStr)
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

- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus._getUserName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.formatValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker.pack (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker.pack (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker — INHERITS → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker — INHERITS → grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getCurrent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getIsEventMission (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrecondition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getQuestId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getTarget (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setCurrent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setIsEventMission (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrecondition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setQuestId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setTarget (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getCurrentProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTitle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTotalProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setCurrentProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTitle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTotalProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.quests_packer — IMPORTS → constants (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer — IMPORTS → logging (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:26Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 80 relationships.
- 2026-12-13T12:18:56Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 80 relationships.
