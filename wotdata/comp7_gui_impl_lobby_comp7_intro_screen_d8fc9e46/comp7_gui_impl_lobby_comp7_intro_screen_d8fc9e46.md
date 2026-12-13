# comp7.gui.impl.lobby.comp7_intro_screen runtime API

- Module: comp7.gui.impl.lobby.comp7_intro_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:01Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_intro_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7IntroScreen", 
    "IComp7Controller", 
    "IntroScreen", 
    "IntroScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency", 
    "updateComp7LastSeason"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7IntroScreen__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller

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

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._onLoading

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getQualificationBattlesCount", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setQualificationBattlesCount", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getQualificationBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setQualificationBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setVehicleLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.YearState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_intro_screen.updateComp7LastSeason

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

- comp7.gui.impl.lobby.comp7_intro_screen.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._onLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen — INHERITS → comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getQualificationBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setQualificationBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:01Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 103 relationships.
