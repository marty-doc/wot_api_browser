# gui.prb_control.prb_helpers runtime API

- Module: gui.prb_control.prb_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:04Z
- Symbols: 365
- Resources: 0

## Runtime symbols

### gui.prb_control.prb_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BadgeLayouts", 
    "BadgesHelper", 
    "DefaultVehicleAutoSearchHelper", 
    "IItemsCache", 
    "IPlatoonController", 
    "IVehicleAutoSearchHelper", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_TYPE_TO_VEH_CRITERIA", 
    "REQ_CRITERIA", 
    "Vehicle", 
    "_findFirstPrefixBadge", 
    "_logger", 
    "buildBadge", 
    "collectModeNameKwargsByPrbType", 
    "collectModeNameKwargsByQueueType", 
    "dependency", 
    "getModeNameKwargs", 
    "logging", 
    "typing", 
    "viewvalues"
  ]
}

### gui.prb_control.prb_helpers.BadgeLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PREFIX", 
    "SUFFIX"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.prb_control.prb_helpers.BadgesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.BadgesHelper"
}

### gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.BadgesHelper"
}

### gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getSelectedBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.BadgesHelper"
}

### gui.prb_control.prb_helpers.BadgesHelper.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.BadgesHelper"
}

### gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesLevelsChecker", 
    "itemsCache", 
    "platoonCtrl"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.IVehicleAutoSearchHelper"
  ]
}

### gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper"
}

### gui.prb_control.prb_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.prb_control.prb_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.IItemsCache"
}

### gui.prb_control.prb_helpers.IPlatoonController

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

### gui.prb_control.prb_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IPlatoonController"
}

### gui.prb_control.prb_helpers.IVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesLevelsChecker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.prb_helpers.IVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.IVehicleAutoSearchHelper"
}

### gui.prb_control.prb_helpers.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.prb_helpers.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.REQ_CRITERIA"
}

### gui.prb_control.prb_helpers.Vehicle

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

### gui.prb_control.prb_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_helpers.Vehicle"
}

### gui.prb_control.prb_helpers._findFirstPrefixBadge

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_helpers._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.prb_helpers.buildBadge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_helpers.collectModeNameKwargsByPrbType

- Kind: function
- Signature: (prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_helpers.collectModeNameKwargsByQueueType

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_helpers.getModeNameKwargs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_helpers.viewvalues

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

- gui.prb_control.prb_helpers.BadgeLayouts — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.prb_helpers.BadgesHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.BadgesHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.prb_helpers.BadgesHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.prb_helpers.BadgesHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.prb_helpers.BadgesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper — INHERITS → gui.prb_control.prb_helpers.IVehicleAutoSearchHelper (Runtime class __bases__)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_METHOD → gui.prb_control.prb_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_METHOD → gui.prb_control.prb_helpers.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_METHOD → gui.prb_control.prb_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_METHOD → gui.prb_control.prb_helpers.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_PROPERTY → gui.prb_control.prb_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_PROPERTY → gui.prb_control.prb_helpers.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.prb_helpers.IItemsCache — DECLARES_PROPERTY → gui.prb_control.prb_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.prb_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — DECLARES_METHOD → gui.prb_control.prb_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.prb_helpers.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.prb_helpers.IVehicleAutoSearchHelper — DECLARES_METHOD → gui.prb_control.prb_helpers.IVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- gui.prb_control.prb_helpers.IVehicleAutoSearchHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.prb_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.prb_helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_METHOD → gui.prb_control.prb_helpers.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.health (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.level (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.name (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.role (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.type (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — DECLARES_PROPERTY → gui.prb_control.prb_helpers.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.prb_helpers.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.prb_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.prb_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.prb_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.prb_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:04Z | runtime_introspection | Read-only REPL inventory: 365 symbols and 359 relationships.
