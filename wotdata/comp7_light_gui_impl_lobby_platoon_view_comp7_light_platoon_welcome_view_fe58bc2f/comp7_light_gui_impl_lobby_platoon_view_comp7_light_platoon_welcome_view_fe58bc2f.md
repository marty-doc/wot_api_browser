# comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view runtime API

- Module: comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:36Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Comp7LightWelcomeView", 
    "IComp7LightController", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "WelcomeView", 
    "absolute_import", 
    "backport", 
    "comp7_light_prb_helpers", 
    "dependency", 
    "getPlatoonBonusState"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7LightWelcomeView__comp7LightController", 
    "_Comp7LightWelcomeView__onCreateForSeven", 
    "_Comp7LightWelcomeView__onCreateForTwo", 
    "_Comp7LightWelcomeView__platoonController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_initButtons", 
    "_layoutID", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForSeven

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController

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

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController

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

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView"
}

### comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.getPlatoonBonusState

- Kind: function
- Signature: (*args, **kwargs)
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

- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForSeven (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._Comp7LightWelcomeView__onCreateForTwo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._initButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.Comp7LightWelcomeView — INHERITS → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view — IMPORTS → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.comp7_light_platoon_welcome_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:46Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 107 relationships.
