# battle_royale.messenger.formatters.service_channel runtime API

- Module: battle_royale.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:59Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### battle_royale.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BRProgressionAchievesFormatter", 
    "BRProgressionLockButtonDecorator", 
    "BRProgressionSystemMessageFormatter", 
    "IBattleRoyaleController", 
    "LOOTBOX_TOKEN_PREFIX", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "absolute_import", 
    "backport", 
    "deepcopy", 
    "dependency", 
    "g_settings", 
    "text_styles", 
    "viewvalues"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BRProgressionAchievesFormatter__BATTLE_PASS_TEMPLATE", 
    "_BRProgressionAchievesFormatter__LOOTBOX_TEMPLATE", 
    "_BRProgressionAchievesFormatter__STPCOIN_TEMPLATE", 
    "_BULLET", 
    "_SEPARATOR", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BRProgressionLockButtonDecorator__update", 
    "_BRProgressionLockButtonDecorator__updateEntityButtons", 
    "_brProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BRProgressionSystemMessageFormatter__BATTLE_ROYALE_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__ST_PATRICK_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__battleRoyaleController", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._formatSingleStageCompletion

- Kind: method
- Signature: (self, message, stageInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter"
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController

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

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_royale.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### battle_royale.messenger.formatters.service_channel.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.messenger.formatters.service_channel.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._make (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator.clear (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- battle_royale.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:13Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
