# comp7.arena_components.comp7_equipment_component runtime API

- Module: comp7.arena_components.comp7_equipment_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:37Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### comp7.arena_components.comp7_equipment_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7CoreEquipmentComponent", 
    "Comp7EquipmentComponent", 
    "IComp7Controller", 
    "_AoeHealEffect", 
    "_Comp7AoeHealEffect", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Kind: method
- Signature: (self, eventID, vehicleID, value, effectClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
  ]
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller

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

### comp7.arena_components.comp7_equipment_component.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

### comp7.arena_components.comp7_equipment_component._AoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

### comp7.arena_components.comp7_equipment_component._AoeHealEffect._getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component._AoeHealEffect"
}

### comp7.arena_components.comp7_equipment_component._AoeHealEffect._updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.arena_components.comp7_equipment_component._AoeHealEffect"
}

### comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7AoeHealEffect__comp7Controller", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
  ]
}

### comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent — INHERITS → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.bans (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.isElite (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.progression (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.rating (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.subModes (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7.arena_components.comp7_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component._AoeHealEffect — INHERITS → comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect — DECLARES_PROPERTY → comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect._modeController (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect — INHERITS → comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:37Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
