# comp7.messenger.formatters.service_channel runtime API

- Module: comp7.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:17Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### comp7.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ARENA_GUI_TYPE", 
    "BattleResultsFormatter", 
    "BigWorld", 
    "Comp7BattleQuestsFormatter", 
    "Comp7BattleResultsFormatter", 
    "Comp7QualificationRewardsFormatter", 
    "Comp7QuestType", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "IComp7Controller", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "RECORD_DB_IDS", 
    "SCENARIO_RESULT", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chain", 
    "dependency", 
    "g_settings", 
    "getComp7QuestType", 
    "isComp7Quest", 
    "logging", 
    "time_utils"
  ]
}

### comp7.messenger.formatters.service_channel.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleResultsFormatter__BRResultKeys", 
    "_BattleResultsFormatter__FLResultsKeys", 
    "_BattleResultsFormatter__MTResultKeys", 
    "_BattleResultsFormatter__StPatrickKeys", 
    "_BattleResultsFormatter__battleRoyaleController", 
    "_BattleResultsFormatter__battleRoyaleProgressionCtrl", 
    "_BattleResultsFormatter__eventsCache", 
    "_BattleResultsFormatter__getBrProgressionTokenQuestBonus", 
    "_BattleResultsFormatter__getCoinsQuestBonus", 
    "_BattleResultsFormatter__getRestBonusXPFactor", 
    "_BattleResultsFormatter__goldTemplateKey", 
    "_BattleResultsFormatter__lobbyContext", 
    "_BattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_BattleResultsFormatter__makeBRCoinString", 
    "_BattleResultsFormatter__makeBRProgressionTokenString", 
    "_BattleResultsFormatter__makeBattlePassProgressionString", 
    "_BattleResultsFormatter__makeCommendationsString", 
    "_BattleResultsFormatter__makeCreditsExString", 
    "_BattleResultsFormatter__makeCurrencyString", 
    "_BattleResultsFormatter__makeFLModifierString", 
    "_BattleResultsFormatter__makeGoldString", 
    "_BattleResultsFormatter__makeMapsTrainingMsgCtx", 
    "_BattleResultsFormatter__makeMapsTrainingRewardsMsg", 
    "_BattleResultsFormatter__makePiggyBankString", 
    "_BattleResultsFormatter__makeQuestsAchieve", 
    "_BattleResultsFormatter__makeRankedBonusString", 
    "_BattleResultsFormatter__makeRankedFlowStrings", 
    "_BattleResultsFormatter__makeSTPCoinString", 
    "_BattleResultsFormatter__makeVehicleLockString", 
    "_BattleResultsFormatter__makeXpExString", 
    "_BattleResultsFormatter__questsTemplateKey", 
    "_BattleResultsFormatter__rankedController", 
    "_BattleResultsFormatter__restBonusCtrl", 
    "_battleResultKeys", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "_getBattleResultsKey", 
    "_getBattleTypeDescr", 
    "_getFairplayData", 
    "_prepareFormatData", 
    "format", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7BattleQuestsFormatter__comp7Ctrl", 
    "_Comp7BattleQuestsFormatter__formatTokensReward", 
    "_Comp7BattleQuestsFormatter__formatWeeklyReward", 
    "_Comp7BattleQuestsFormatter__getComp7Quests", 
    "_Comp7BattleQuestsFormatter__getDossierPopUps", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatTokensReward

- Kind: method
- Signature: (self, message, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatWeeklyReward

- Kind: method
- Signature: (message, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getComp7Quests

- Kind: method
- Signature: (self, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getDossierPopUps

- Kind: method
- Signature: (dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter.format

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7BattleResultsFormatter__COMP7QualificationResultsKeys", 
    "_Comp7BattleResultsFormatter__COMP7SeasonResultsKeys", 
    "_Comp7BattleResultsFormatter__comp7Controller", 
    "_Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx", 
    "_Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx", 
    "_formatMessages", 
    "_getFairplayData", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter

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

### comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter"
}

### comp7.messenger.formatters.service_channel.Comp7QuestType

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

### comp7.messenger.formatters.service_channel.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7QuestType"
}

### comp7.messenger.formatters.service_channel.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

### comp7.messenger.formatters.service_channel.IComp7Controller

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

### comp7.messenger.formatters.service_channel.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

### comp7.messenger.formatters.service_channel.MessageData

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

### comp7.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

### comp7.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

### comp7.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

### comp7.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

### comp7.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter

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

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### comp7.messenger.formatters.service_channel.SCENARIO_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

### comp7.messenger.formatters.service_channel.TimeFormatter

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

### comp7.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

### comp7.messenger.formatters.service_channel._logger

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

### comp7.messenger.formatters.service_channel.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.messenger.formatters.service_channel.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.messenger.formatters.service_channel.isComp7Quest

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

- comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatTokensReward (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatWeeklyReward (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getComp7Quests (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getDossierPopUps (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7QuestType — DECLARES_METHOD → comp7.messenger.formatters.service_channel.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_METHOD → comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.bans (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.isElite (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.progression (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.rating (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.subModes (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → comp7.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.messenger.formatters.service_channel — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:17Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 145 relationships.
