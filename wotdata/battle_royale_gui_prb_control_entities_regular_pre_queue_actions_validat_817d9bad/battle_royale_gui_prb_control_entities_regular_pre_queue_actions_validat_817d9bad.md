# battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:53Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "BattleRoyaleActionsValidator", 
    "BattleRoyaleValidator", 
    "IBattleRoyaleController", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "PrimeTimeStatus", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.g_currentVehicle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:09Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 68 relationships.
