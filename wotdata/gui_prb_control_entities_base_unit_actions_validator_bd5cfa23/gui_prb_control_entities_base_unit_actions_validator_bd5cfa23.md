# gui.prb_control.entities.base.unit.actions_validator runtime API

- Module: gui.prb_control.entities.base.unit.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:48Z
- Symbols: 332
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BaseActionsValidator", 
    "CommanderValidator", 
    "ExceptDevModeValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitLevelsValidator", 
    "UnitPlayerValidator", 
    "UnitSlotsValidator", 
    "UnitStateValidator", 
    "UnitVehiclesValidator", 
    "ValidationResult", 
    "Vehicle", 
    "findFirst", 
    "g_currentVehicle"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator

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

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.CommanderValidator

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

### gui.prb_control.entities.base.unit.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UNIT_RESTRICTION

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

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getLevelsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getPlayerValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getSlotsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getStateValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getVehiclesValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_areVehiclesSelected", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._areVehiclesSelected

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator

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

### gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator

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

### gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator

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

### gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_getVehiclesInfo", 
    "_isCheckForRent", 
    "_isValidMode", 
    "_isVehicleSuitableForMode", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isCheckForRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isValidMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult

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

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.actions_validator.Vehicle"
}

### gui.prb_control.entities.base.unit.actions_validator.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.actions_validator.g_currentVehicle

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

- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.CommanderValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._areVehiclesSelected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isCheckForRent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isValidMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_validator.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.actions_validator.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.base.unit.actions_validator.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:48Z | runtime_introspection | Read-only REPL inventory: 332 symbols and 330 relationships.
