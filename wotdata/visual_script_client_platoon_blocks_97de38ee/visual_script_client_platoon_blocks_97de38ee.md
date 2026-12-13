# visual_script_client.platoon_blocks runtime API

- Module: visual_script_client.platoon_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:01Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### visual_script_client.platoon_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "IPlatoonController", 
    "Meta", 
    "OnPlatoonStateChanged", 
    "PlatoonMeta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "events", 
    "shared"
  ]
}

### visual_script_client.platoon_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.platoon_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.platoon_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Block"
}

### visual_script_client.platoon_blocks.IPlatoonController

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

### visual_script_client.platoon_blocks.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.IPlatoonController"
}

### visual_script_client.platoon_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.platoon_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.Meta"
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnPlatoonStateChanged__enablePlatoonLighting", 
    "_OnPlatoonStateChanged__onPlatoonTankEnter", 
    "_OnPlatoonStateChanged__onPlatoonTankLeave", 
    "_OnPlatoonStateChanged__subscribe", 
    "_OnPlatoonStateChanged__unsubscribe", 
    "_PLAYER_INDEX", 
    "_platoonController"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.platoon_blocks.PlatoonMeta"
  ]
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__enablePlatoonLighting

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankEnter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankLeave

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

### visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.OnPlatoonStateChanged"
}

### visual_script_client.platoon_blocks.PlatoonMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.platoon_blocks.PlatoonMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

### visual_script_client.platoon_blocks.PlatoonMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

### visual_script_client.platoon_blocks.PlatoonMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

### visual_script_client.platoon_blocks.PlatoonMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.platoon_blocks.PlatoonMeta"
}

### visual_script_client.platoon_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.platoon_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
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

- visual_script_client.platoon_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — DECLARES_METHOD → visual_script_client.platoon_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.platoon_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.canStartSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.cancelSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.createPlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.destroyUI (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getChannelController (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getFunctionalState (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPermissions (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPopoverParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPrbEntity (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getQueueType (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getSquadManStates (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isInCoolDown (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isInPlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isInQueue (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isInSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.leavePlatoon (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.setPopoverParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.startSearch (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — DECLARES_METHOD → visual_script_client.platoon_blocks.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- visual_script_client.platoon_blocks.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — DECLARES_METHOD → visual_script_client.platoon_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.platoon_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — DECLARES_METHOD → visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__enablePlatoonLighting (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — DECLARES_METHOD → visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankEnter (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — DECLARES_METHOD → visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__onPlatoonTankLeave (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — DECLARES_METHOD → visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__subscribe (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — DECLARES_METHOD → visual_script_client.platoon_blocks.OnPlatoonStateChanged._OnPlatoonStateChanged__unsubscribe (Runtime class dictionary)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.platoon_blocks.OnPlatoonStateChanged — INHERITS → visual_script_client.platoon_blocks.PlatoonMeta (Runtime class __bases__)
- visual_script_client.platoon_blocks.PlatoonMeta — DECLARES_METHOD → visual_script_client.platoon_blocks.PlatoonMeta.blockAspects (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta — DECLARES_METHOD → visual_script_client.platoon_blocks.PlatoonMeta.blockCategory (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta — DECLARES_METHOD → visual_script_client.platoon_blocks.PlatoonMeta.blockColor (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta — DECLARES_METHOD → visual_script_client.platoon_blocks.PlatoonMeta.blockIcon (Runtime class dictionary)
- visual_script_client.platoon_blocks.PlatoonMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.platoon_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.platoon_blocks — IMPORTS → gui.shared (Runtime module namespace reference)
- visual_script_client.platoon_blocks — IMPORTS → gui.shared.events (Runtime module namespace reference)
- visual_script_client.platoon_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:01Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 92 relationships.
