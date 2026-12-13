# comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:05Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleQuestsFlag", 
    "Comp7QuestsFlag", 
    "IComp7Controller", 
    "absolute_import", 
    "constants", 
    "dependency"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getLabelAndFlagType

- Kind: method
- Signature: (cls, totalCount, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getQuests

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7QuestsFlag__comp7Controller", 
    "_getQuests"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag._getQuests

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getQuests (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag._getQuests (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.Comp7QuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags — IMPORTS → constants (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:13Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 70 relationships.
