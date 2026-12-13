# comp7.messenger.formatters.token_quest_subformatters runtime API

- Module: comp7.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:10Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### comp7.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Comp7QualificationRewardsFormatter", 
    "Comp7QuestType", 
    "Comp7RewardsFormatter", 
    "IComp7Controller", 
    "MessageData", 
    "R", 
    "SyncTokenQuestsSubFormatter", 
    "TimeFormatter", 
    "absolute_import", 
    "backport", 
    "comp7_i18n_helpers", 
    "comp7_quest_helpers", 
    "comp7_shared", 
    "dependency", 
    "g_settings", 
    "getMergedBonusesFromDicts", 
    "qualificationQuestIDBySeasonNumber", 
    "time_utils"
  ]
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BULLET", 
    "_SEPARATOR", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType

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

### comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_Comp7RewardsFormatter__PERIODIC_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__QUALIFICATION_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__RANK_NAME_KEYS", 
    "_Comp7RewardsFormatter__REGULAR_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__R_SYS_MESSAGES", 
    "_Comp7RewardsFormatter__comp7Ctrl", 
    "_Comp7RewardsFormatter__formatPeriodicRewardMessage", 
    "_Comp7RewardsFormatter__formatQualificationRewardMessage", 
    "_Comp7RewardsFormatter__formatRegularMessage", 
    "_Comp7RewardsFormatter__formatRegularRewardMessage", 
    "_Comp7RewardsFormatter__formatTokensRewardMessage", 
    "_Comp7RewardsFormatter__getQualificationQuestID", 
    "_Comp7RewardsFormatter__getQualificationRanks", 
    "_Comp7RewardsFormatter__getRankName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter"
  ]
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatPeriodicRewardMessage

- Kind: method
- Signature: (self, message, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatQualificationRewardMessage

- Kind: method
- Signature: (self, message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularMessage

- Kind: method
- Signature: (self, message, rewardsData, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularRewardMessage

- Kind: method
- Signature: (self, message, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatTokensRewardMessage

- Kind: method
- Signature: (self, message, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationRanks

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getRankName

- Kind: method
- Signature: (self, rankIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter.format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller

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

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

### comp7.messenger.formatters.token_quest_subformatters.MessageData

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

### comp7.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

### comp7.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

### comp7.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

### comp7.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

### comp7.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

### comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### comp7.messenger.formatters.token_quest_subformatters.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.messenger.formatters.token_quest_subformatters.qualificationQuestIDBySeasonNumber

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

- comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatPeriodicRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatQualificationRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatTokensRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationQuestID (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationRanks (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getRankName (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.bans (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isElite (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.progression (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.rating (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.subModes (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → comp7.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:18Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 103 relationships.
