# comp7.gui.impl.lobby.page.comp7_platoon_presenter runtime API

- Module: comp7.gui.impl.lobby.page.comp7_platoon_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:05Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.page.comp7_platoon_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7PlatoonPresenter", 
    "IComp7Controller", 
    "IPlatoonController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7PlatoonPresenter__comp7Controller", 
    "_Comp7PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._onInventoryUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller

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

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Kind: method
- Signature: (self, extendedSquadInfoVo, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._onInventoryUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter — INHERITS → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:05Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 140 relationships.
