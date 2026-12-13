# comp7_light.gui.prb_control.entities.squad.actions_validator runtime API

- Module: comp7_light.gui.prb_control.entities.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:49Z
- Symbols: 120
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7_LIGHT", 
    "BaseActionsValidator", 
    "CommanderValidator", 
    "Comp7LightSquadActionsValidator", 
    "IComp7LightController", 
    "IPlatoonController", 
    "IS_DEVELOPMENT", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitPlayerValidator", 
    "UnitSlotsValidator", 
    "ValidationResult", 
    "_Comp7LightModeStatusValidator", 
    "_Comp7LightPlayerValidator", 
    "_Comp7LightSlotValidator", 
    "_Comp7LightVehiclesValidator", 
    "_PrimeTimeValidator", 
    "_UnitSlotsValidator", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult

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

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightModeStatusValidator__isModeOfflineForPlayer", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._Comp7LightModeStatusValidator__isModeOfflineForPlayer

- Kind: method
- Signature: (pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7LightPlayerValidator__comp7LightController", 
    "_Comp7LightPlayerValidator__platoonController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator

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

### comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator"
}

### comp7_light.gui.prb_control.entities.squad.actions_validator.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.Comp7LightSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._Comp7LightModeStatusValidator__isModeOfflineForPlayer (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightModeStatusValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightPlayerValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightSlotValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._Comp7LightVehiclesValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.actions_validator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:49Z | runtime_introspection | Read-only REPL inventory: 120 symbols and 120 relationships.
