# comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:07Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseSeasonManager", 
    "BattleTypesDropDownItems", 
    "COMP7_ARCHIVE_NAMES", 
    "COMP7_SEASON_NUMBERS", 
    "Comp7SeasonsManager", 
    "IComp7Controller", 
    "PROFILE_DROPDOWN_KEYS", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getArchiveName", 
    "getComp7DossierStats", 
    "getComp7SeasonManagers", 
    "getDropdownKeyByArchiveName", 
    "getDropdownKeyBySeason", 
    "getSeasonName", 
    "isComp7Archive"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addSeasonToDropDown", 
    "_getLastActiveSeason", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "setSeason"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown

- Kind: method
- Signature: (itemsList, seasonID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleTypesDropDownItems__addEntry", 
    "addByKey", 
    "addWithKeyAndLabel"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry

- Kind: method
- Signature: (self, key, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel

- Kind: method
- Signature: (self, key, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7SeasonsManager__comp7Controller", 
    "_addSeasonToDropDown", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._addSeasonToDropDown

- Kind: method
- Signature: (itemsList, seasonID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._getSeasonsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._makeSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._showSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getArchiveName

- Kind: function
- Signature: (battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getComp7DossierStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getComp7SeasonManagers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getDropdownKeyByArchiveName

- Kind: function
- Signature: (archiveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getDropdownKeyBySeason

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.getSeasonName

- Kind: function
- Signature: (battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.isComp7Archive

- Kind: function
- Signature: (battleType)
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

- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — INHERITS → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._addSeasonToDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._getSeasonsProvider (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._makeSeasonsDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager._showSeasonsDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager.addSeasonsDropdown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager.getStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.Comp7SeasonsManager — INHERITS → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.profile.seasons_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:15Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 86 relationships.
