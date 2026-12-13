# comp7.gui.game_control.award_controller runtime API

- Module: comp7.gui.game_control.award_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:39Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### comp7.gui.game_control.award_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaType", 
    "COMP7_YEARLY_REWARD_TOKEN", 
    "Comp7InvoiceRewardHandler", 
    "Comp7PunishWindowHandler", 
    "Comp7QuestRewardHandler", 
    "Comp7QuestType", 
    "FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "INVOICE_ASSET", 
    "MultiTypeServiceChannelHandler", 
    "PENALTY_TYPES", 
    "PunishWindowHandler", 
    "R", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_events", 
    "dependency", 
    "getComp7QuestType", 
    "getFairplayViolationLocale", 
    "getPenaltyTypeAndViolationName", 
    "getRequiredTokensCountToComplete", 
    "getTillTimeByResource", 
    "isComp7VisibleQuest", 
    "logging", 
    "parseComp7RanksQuestID", 
    "qualificationQuestIDBySeasonNumber", 
    "showComp7BanWindow", 
    "typing"
  ]
}

### comp7.gui.game_control.award_controller.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.game_control.award_controller.COMP7_YEARLY_REWARD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7InvoiceRewardHandler__RETRY_TIMES", 
    "_Comp7InvoiceRewardHandler__comp7Ctrl", 
    "_Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed", 
    "_Comp7InvoiceRewardHandler__onEntitlementsUpdated", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_showAward", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.Comp7PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7QuestRewardHandler__comp7Ctrl", 
    "_Comp7QuestRewardHandler__comp7ShopCtrl", 
    "_Comp7QuestRewardHandler__getComp7CompletedQuests", 
    "_Comp7QuestRewardHandler__getRanksQuestSortKey", 
    "_Comp7QuestRewardHandler__getTokensQuestSortKey", 
    "_Comp7QuestRewardHandler__onEventCacheSyncCompleted", 
    "_Comp7QuestRewardHandler__showAward", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getComp7CompletedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getRanksQuestSortKey

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getTokensQuestSortKey

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__onEventCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__showAward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

### comp7.gui.game_control.award_controller.Comp7QuestType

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

### comp7.gui.game_control.award_controller.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestType"
}

### comp7.gui.game_control.award_controller.IComp7Controller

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

### comp7.gui.game_control.award_controller.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

### comp7.gui.game_control.award_controller.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.game_control.award_controller.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

### comp7.gui.game_control.award_controller.INVOICE_ASSET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BPCOIN", 
    "CREDITS", 
    "CRYSTAL", 
    "DATA", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FORT_RESOURCE", 
    "FREE_XP", 
    "GOLD", 
    "PREMIUM", 
    "PURCHASE"
  ], 
  "bases": []
}

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler"
}

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler"
}

### comp7.gui.game_control.award_controller.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.award_controller.PunishWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PunishWindowHandler__notificationMgr", 
    "_showAward", 
    "_showBanWindow", 
    "_showPenaltyWindow", 
    "_showWarningWindow", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### comp7.gui.game_control.award_controller.PunishWindowHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.PunishWindowHandler._showBanWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.PunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7.gui.game_control.award_controller.ServiceChannelHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_needToShowAward", 
    "eventsCache", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

### comp7.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

### comp7.gui.game_control.award_controller.ServiceChannelHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

### comp7.gui.game_control.award_controller.ServiceChannelHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

### comp7.gui.game_control.award_controller.TimeFormatter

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

### comp7.gui.game_control.award_controller.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

### comp7.gui.game_control.award_controller._logger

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

### comp7.gui.game_control.award_controller.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.getFairplayViolationLocale

- Kind: function
- Signature: (violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.getPenaltyTypeAndViolationName

- Kind: function
- Signature: (fairplayViolations, banDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.getRequiredTokensCountToComplete

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.getTillTimeByResource

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.isComp7VisibleQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.parseComp7RanksQuestID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.qualificationQuestIDBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.award_controller.showComp7BanWindow

- Kind: function
- Signature: (*args, **kwargs)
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

- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdated (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7PunishWindowHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.Comp7PunishWindowHandler.channelType (Runtime property descriptor)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler — INHERITS → gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getComp7CompletedQuests (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getRanksQuestSortKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getTokensQuestSortKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__onEventCacheSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestRewardHandler.fini (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler — INHERITS → gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7QuestType — DECLARES_METHOD → comp7.gui.game_control.award_controller.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.award_controller.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.PENALTY_TYPES — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler — DECLARES_PROPERTY → comp7.gui.game_control.award_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- comp7.gui.game_control.award_controller.PunishWindowHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- comp7.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7.gui.game_control.award_controller.ServiceChannelHandler.init (Runtime class dictionary)
- comp7.gui.game_control.award_controller.ServiceChannelHandler — INHERITS → gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — DECLARES_METHOD → comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.award_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.award_controller — IMPORTS → ArenaType (Runtime module namespace reference)
- comp7.gui.game_control.award_controller — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.game_control.award_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.game_control.award_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.award_controller — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.game_control.award_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:39Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 119 relationships.
