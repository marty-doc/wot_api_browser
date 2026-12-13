# comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view runtime API

- Module: comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:05Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Comp7WelcomeView", 
    "IComp7Controller", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "WelcomeView", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_prb_helpers", 
    "dependency", 
    "getPlatoonBonusState", 
    "logging", 
    "strButtons"
  ]
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7WelcomeView__comp7Ctrl", 
    "_Comp7WelcomeView__onCreateForSeven", 
    "_Comp7WelcomeView__onCreateForTwo", 
    "_Comp7WelcomeView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_initButtons", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForSeven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView"
}

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view._logger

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

### comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.getPlatoonBonusState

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

- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForSeven (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._Comp7WelcomeView__onCreateForTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._initButtons (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.Comp7WelcomeView — INHERITS → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view — IMPORTS → comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.comp7_platoon_welcome_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:05Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 148 relationships.
