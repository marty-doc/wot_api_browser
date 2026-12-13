# battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:12Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_ROYALE_GROUPS_ID", 
    "BaseQuestFlagsGetter", 
    "BattleQuestsFlag", 
    "BattleRoyaleQuestFlagsGetter", 
    "HANGAR_HEADER_QUESTS", 
    "IBattleRoyaleController", 
    "ONE_DAY", 
    "QuestFlagTypes", 
    "R", 
    "_BattleRoyaleQuestsFlag", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getActiveQuestLabel", 
    "icons", 
    "registerQuestFlag", 
    "registerQuestFlags", 
    "showMissionsCategories", 
    "time_utils"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BATTLE_ROYALE_GROUPS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALL_QUEST_FLAGS", 
    "_BaseQuestFlagsGetter__getAllQuestFlags", 
    "_SUPPORTED_FLAGS", 
    "_isQuestFlagsVisible", 
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType

- Kind: method
- Signature: (cls, totalCount, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleRoyaleQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes", 
    "constants_utils.ConstInjector"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleQuestsFlag__battleRoyaleController", 
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag._getLabelAndFlagType

- Kind: method
- Signature: (cls, totalCount, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.getActiveQuestLabel

- Kind: function
- Signature: (total, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlag

- Kind: function
- Signature: (questFlagType, flagCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlags

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.showMissionsCategories

- Kind: function
- Signature: (missionID=, groupID=, anchor=)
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

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleRoyaleQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:12Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 59 relationships.
