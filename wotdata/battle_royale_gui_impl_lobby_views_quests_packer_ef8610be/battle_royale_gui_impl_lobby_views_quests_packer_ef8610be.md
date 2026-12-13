# battle_royale.gui.impl.lobby.views.quests_packer runtime API

- Module: battle_royale.gui.impl.lobby.views.quests_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:51Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.quests_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BRDailyQuestUIDataPacker", 
    "BattleQuestUIDataPacker", 
    "BonusUIPacker", 
    "DECORATION_SIZES", 
    "DailyQuestModel", 
    "IEventsCache", 
    "PreformattedConditionModel", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "findFirstConditionModel", 
    "getBonusPacker", 
    "getEventUIDataPacker", 
    "logging", 
    "packQuestBonusModelAndTooltipData"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRDailyQuestUIDataPacker__resolveQuestIcon", 
    "_packBonuses", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonusConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packDefaultConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.quests_packer.DECORATION_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BONUS", 
    "CARDS", 
    "DAILY", 
    "DETAILS", 
    "DISCOUNT", 
    "MARATHON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getDescrData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTitleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setDescrData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setSortKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTitleData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

### battle_royale.gui.impl.lobby.views.quests_packer._logger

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

### battle_royale.gui.impl.lobby.views.quests_packer.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.quests_packer.getBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.quests_packer.getEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.quests_packer.packQuestBonusModelAndTooltipData

- Kind: function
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

- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.DECORATION_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.getIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.setIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getEarned (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setEarned (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.quests_packer — IMPORTS → constants (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.quests_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.quests_packer — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:08Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 103 relationships.
