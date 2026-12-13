# comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:01Z
- Symbols: 183
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BattlesCountFormatter", 
    "COMP7_OFFER_PREFIX", 
    "COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX", 
    "COMP7_YEARLY_REWARD_TOKEN", 
    "Comp7ParsedQuestID", 
    "Comp7QuestType", 
    "IComp7Controller", 
    "IEventsCache", 
    "IItemsCache", 
    "ItemsCache", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "first", 
    "getComp7OfferWeeklyQuestsRewardTokenPrefix", 
    "getComp7QuestType", 
    "getComp7WeeklyQuestsCompleteToken", 
    "getDefaultMissionsBonusConditionsFormatter", 
    "getDefaultPostBattleCondFormatter", 
    "getDefaultVehicleCondFormatter", 
    "getDescriptionAndProgressFromC11nDecalQuest", 
    "getOwnedWeeklyRewardTokens", 
    "getPeriodicQuestsByDivision", 
    "getRequiredTokensCountToComplete", 
    "hasAvailableOfferTokens", 
    "hasAvailableOfferYearlyRewardGiftTokens", 
    "hasYearlyRewardToken", 
    "isComp7OfferYearlyRewardGiftToken", 
    "isComp7OfferYearlyRewardToken", 
    "isComp7Quest", 
    "isComp7VisibleQuest", 
    "isFirstWeeklyQuest", 
    "isWeeklyRewardClaimable", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "offerWeeklyQuestsRewardTokenPrefixBySeasonNumber", 
    "parseComp7PeriodicQuestID", 
    "parseComp7RanksQuestID", 
    "parseQuestsByDivision", 
    "re", 
    "typing", 
    "viewitems", 
    "weeklyQuestsCompleteTokenName"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_OFFER_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_YEARLY_REWARD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ParsedQuestID__questIDMatcher", 
    "extraInfo", 
    "questType", 
    "season"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ItemsCache__invalidateData", 
    "_ItemsCache__invalidateFullData", 
    "_ItemsCache__pe_onDossiersResync", 
    "_ItemsCache__pe_onInventoryResync", 
    "_ItemsCache__pe_onStatsResync", 
    "_onCenterIsLongDisconnected", 
    "_onResync", 
    "clear", 
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "isSynced", 
    "items", 
    "onDisconnected", 
    "request", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.IItemsCache"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateFullData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onDossiersResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onInventoryResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onStatsResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onResync

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers._logger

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7OfferWeeklyQuestsRewardTokenPrefix

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7WeeklyQuestsCompleteToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultMissionsBonusConditionsFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultPostBattleCondFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultVehicleCondFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDescriptionAndProgressFromC11nDecalQuest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getOwnedWeeklyRewardTokens

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getPeriodicQuestsByDivision

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getRequiredTokensCountToComplete

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasAvailableOfferTokens

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasAvailableOfferYearlyRewardGiftTokens

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasYearlyRewardToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7OfferYearlyRewardGiftToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7OfferYearlyRewardToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7Quest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7VisibleQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isFirstWeeklyQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isWeeklyRewardClaimable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isWeeklyRewardClaimed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.offerWeeklyQuestsRewardTokenPrefixBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseComp7PeriodicQuestID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseComp7RanksQuestID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseQuestsByDivision

- Kind: function
- Signature: (quests, parser, questType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.weeklyQuestsCompleteTokenName

- Kind: function
- Signature: (seasonNumber)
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

- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateFullData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onDossiersResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onInventoryResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onStatsResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onCenterIsLongDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.isSynced (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.request (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache — INHERITS → skeletons.gui.shared.IItemsCache (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers — IMPORTS → re (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:01Z | runtime_introspection | Read-only REPL inventory: 183 symbols and 156 relationships.
