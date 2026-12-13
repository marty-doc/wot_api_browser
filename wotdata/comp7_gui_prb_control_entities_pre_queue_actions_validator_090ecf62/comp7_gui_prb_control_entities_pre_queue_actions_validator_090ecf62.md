# comp7.gui.prb_control.entities.pre_queue.actions_validator runtime API

- Module: comp7.gui.prb_control.entities.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:10Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "Comp7ActionsValidator", 
    "Comp7TournamentValidator", 
    "Comp7Validator", 
    "Comp7VehicleValidator", 
    "IComp7Controller", 
    "PRE_QUEUE_RESTRICTION", 
    "PeriodType", 
    "PreQueueActionsValidator", 
    "SeasonName", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getSeasonNameEnum", 
    "typing"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7TournamentValidator__comp7Controller", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7Validator__comp7Ctrl", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7VehicleValidator__comp7Ctrl", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller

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

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.SeasonName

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

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### comp7.gui.prb_control.entities.pre_queue.actions_validator.getSeasonNameEnum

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

- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator._createStateValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7ActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7TournamentValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7Validator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.Comp7VehicleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.actions_validator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:10Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
