# comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item runtime API

- Module: comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:04Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "Comp7ModeSelectorItem", 
    "IComp7Controller", 
    "ModeSelectorComp7Model", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "ProgressionTooltip", 
    "R", 
    "RankInactivityTooltip", 
    "SeasonName", 
    "absolute_import", 
    "backport", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum", 
    "setBattlePassState", 
    "time_formatters", 
    "time_utils", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7ModeSelectorItem__comp7Controller", 
    "_Comp7ModeSelectorItem__currentSeason", 
    "_Comp7ModeSelectorItem__fillViewModel", 
    "_Comp7ModeSelectorItem__fillWidgetData", 
    "_Comp7ModeSelectorItem__getSeasonTimeLeft", 
    "_Comp7ModeSelectorItem__onDataChange", 
    "_Comp7ModeSelectorItem__updateComp7Data", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__fillWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__onDataChange

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__updateComp7Data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller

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

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model.getWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model.widget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ProgressionTooltip__comp7Controller", 
    "_ProgressionTooltip__updateData", 
    "_ProgressionTooltip__updateProgressionData", 
    "_ProgressionTooltip__updateQualificationdata", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateProgressionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateQualificationdata

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankInactivityTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip"
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.SeasonName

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

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.setBattlePassState

- Kind: function
- Signature: (itemVM)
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

- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__fillViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__fillWidgetData (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__getSeasonTimeLeft (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__onDataChange (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._Comp7ModeSelectorItem__updateComp7Data (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._onDisposing (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem._onInitializing (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.Comp7ModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model.getWidgetType (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model.widget (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorComp7Model — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._ProgressionTooltip__updateQualificationdata (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.ProgressionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.RankInactivityTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- comp7.gui.impl.lobby.mode_selector.items.comp7_mode_selector_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:04Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 103 relationships.
