# battle_royale.gui.prb_control.entities.regular.squad.actions_validator runtime API

- Module: battle_royale.gui.prb_control.entities.regular.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:54Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BattleRoyalSquadSlotsValidator", 
    "BattleRoyaleSquadActionsValidator", 
    "CommanderValidator", 
    "IBattleRoyaleController", 
    "IS_DEVELOPMENT", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitSlotsValidator", 
    "ValidationResult", 
    "_BattleRoyaleValidator", 
    "_BattleRoyaleVehiclesValidator", 
    "_UnitSlotsValidator", 
    "absolute_import", 
    "dependency"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite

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

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.PrimeTimeStatus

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

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult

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

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isValidMode", 
    "_isVehicleSuitableForMode"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isValidMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isVehicleSuitableForMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator"
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyalSquadSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.BattleRoyaleSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isValidMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._BattleRoyaleVehiclesValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator._UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:09Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 76 relationships.
