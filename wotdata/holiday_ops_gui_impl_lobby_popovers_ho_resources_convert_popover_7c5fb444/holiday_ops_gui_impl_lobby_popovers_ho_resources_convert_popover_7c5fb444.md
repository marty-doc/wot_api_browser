# holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover runtime API

- Module: holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:08Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ConvertResourcesProcessor", 
    "ConverterInfoTooltipType", 
    "DailyTabs", 
    "HOResourcesConvertPopover", 
    "HoResourceModel", 
    "HoResourcesConvertPopoverModel", 
    "HolidayOpsSoundsManager", 
    "IHolidayOpsController", 
    "ILootBoxSystemController", 
    "IWalletController", 
    "NewYearLootBoxes", 
    "NyResourceConverterInfoTooltip", 
    "PopOverViewImpl", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourcesConverterPopup", 
    "SystemMessages", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "g_eventBus", 
    "getRewardKitsCount", 
    "replaceNoneKwargsModel", 
    "showDailyQuests", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConvertResourcesProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType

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

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.DailyTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_HOResourcesConvertPopover__checkConvertResult", 
    "_HOResourcesConvertPopover__hoController", 
    "_HOResourcesConvertPopover__lootBoxes", 
    "_HOResourcesConvertPopover__onChangeResourcesType", 
    "_HOResourcesConvertPopover__onConvertClick", 
    "_HOResourcesConvertPopover__updateAvailableResources", 
    "_HOResourcesConvertPopover__updateBoxesAvailability", 
    "_HOResourcesConvertPopover__updateWallet", 
    "_HOResourcesConvertPopover__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_convert", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onGoToQuests", 
    "_onGoToRewardKits", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._convert

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToRewardKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "convertRate", 
    "getAvailableResources", 
    "getAvailableResourcesType", 
    "getConvertRateType", 
    "getIsBoxesAvailable", 
    "getIsExternal", 
    "getIsWalletAvailable", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "onChangeResourcesType", 
    "onConvertClick", 
    "onGoToQuests", 
    "onGoToRewardKits", 
    "setAvailableResources", 
    "setIsBoxesAvailable", 
    "setIsExternal", 
    "setIsWalletAvailable", 
    "setResourceTypeFrom", 
    "setResourceTypeTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.convertRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getConvertRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsBoxesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsExternal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setAvailableResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsBoxesAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsExternal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip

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

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip._onLoading

- Kind: method
- Signature: (self, tooltipType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ResourcesConverterPopup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE", 
    "SHOW"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings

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

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.getRewardKitsCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showDailyQuests

- Kind: function
- Signature: (subTab=, questId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showLootBoxBuyWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showLootBoxEntry

- Kind: function
- Signature: ()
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

- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.DailyTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getConvertRateType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsBoxesAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsBoxesAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.convertRate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBox (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isActive (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.setSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.useStats (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.eventNames (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ResourcesConverterPopup — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:08Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 171 relationships.
