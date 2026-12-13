# holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:13Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ConverterInfoTooltipType", 
    "HoResourceConverterInfoTooltipModel", 
    "IHolidayOpsController", 
    "NyResourceConverterInfoTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FROM", 
    "TO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getMultiple", 
    "getTooltipType", 
    "setMultiple", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getMultiple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setMultiple

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setTooltipType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceConverterInfoTooltip__hoController", 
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

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip._onLoading

- Kind: method
- Signature: (self, tooltipType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getMultiple (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getTooltipType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setMultiple (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setTooltipType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:13Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 93 relationships.
