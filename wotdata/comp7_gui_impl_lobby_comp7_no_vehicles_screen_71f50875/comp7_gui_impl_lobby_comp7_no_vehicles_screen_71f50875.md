# comp7.gui.impl.lobby.comp7_no_vehicles_screen runtime API

- Module: comp7.gui.impl.lobby.comp7_no_vehicles_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:50Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_no_vehicles_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7NoVehiclesScreen", 
    "ErrorReason", 
    "IComp7Controller", 
    "NoVehiclesScreen", 
    "NoVehiclesScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.COMP7_TOOLTIPS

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

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7NoVehiclesScreen__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_modeController", 
    "_modelClazz", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
  ]
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.ErrorReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CAN_RECOVER_VEHICLES", 
    "DEFAULT", 
    "NOT_BOUGHT_VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller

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

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_NoVehiclesScreen__addListeners", 
    "_NoVehiclesScreen__onClose", 
    "_NoVehiclesScreen__onModeConfigChanged", 
    "_NoVehiclesScreen__onPollServerTime", 
    "_NoVehiclesScreen__onStatusUpdated", 
    "_NoVehiclesScreen__removeListeners", 
    "_NoVehiclesScreen__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_finalize", 
    "_getEvents", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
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

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getErrorReason", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setErrorReason", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getErrorReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.setErrorReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.setVehicleLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.SeasonName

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

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.SeasonState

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

### comp7.gui.impl.lobby.comp7_no_vehicles_screen.YearState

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.comp7_no_vehicles_screen.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.Comp7NoVehiclesScreen — INHERITS → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.ErrorReason — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getErrorReason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.setErrorReason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_no_vehicles_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:01Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 106 relationships.
