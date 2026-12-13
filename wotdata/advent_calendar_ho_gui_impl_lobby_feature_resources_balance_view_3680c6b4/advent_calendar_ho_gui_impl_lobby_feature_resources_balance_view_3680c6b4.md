# advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:26Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "CollectState", 
    "CollectorTooltipType", 
    "ConvertResourcesProcessor", 
    "GladeResourcesState", 
    "HOResourcesConvertPopover", 
    "HoResourceModel", 
    "HoResourcesBalanceModel", 
    "IHolidayOpsController", 
    "IWalletController", 
    "NyResourceCollectorTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceBalancePanel", 
    "ResourceTooltip", 
    "ResourcesConvertPopover", 
    "SimpleNotifier", 
    "ViewComponent", 
    "WindowLayer", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "getCollectingCooldownTime", 
    "getHOGeneralConfig", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "partial", 
    "replaceNoneKwargsModel", 
    "showResourcesConvertDialog", 
    "time_utils"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._convert

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToRewardKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getCollectCooldown", 
    "getCollectState", 
    "getIsFriendHangar", 
    "getIsHintVisible", 
    "getIsResourcesTabOpen", 
    "getIsWalletAvailable", 
    "getResources", 
    "getResourcesType", 
    "onCollectResources", 
    "onGoToResources", 
    "pollCollectCooldown", 
    "setCollectCooldown", 
    "setCollectState", 
    "setIsFriendHangar", 
    "setIsHintVisible", 
    "setIsResourcesTabOpen", 
    "setIsWalletAvailable", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsHintVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsResourcesTabOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsFriendHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsHintVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsResourcesTabOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceCollectorTooltip__itemsCache", 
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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip._onLoading

- Kind: method
- Signature: (self, collectorTooltipType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ResourceBalancePanel__getCollectState", 
    "_ResourceBalancePanel__hoController", 
    "_ResourceBalancePanel__onBalanceUpdated", 
    "_ResourceBalancePanel__onCollectResources", 
    "_ResourceBalancePanel__onGoToResources", 
    "_ResourceBalancePanel__onWalletChanged", 
    "_ResourceBalancePanel__updateCollecting", 
    "_ResourceBalancePanel__updateResources", 
    "_ResourceBalancePanel__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ResourcesConvertPopover__getConfirmator", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_convert", 
    "_onGoToQuests", 
    "_onGoToRewardKits"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._ResourcesConvertPopover__getConfirmator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._convert

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToRewardKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.getCollectingCooldownTime

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.getHOGeneralConfig

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.isCollectingAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.isExtraCollectingAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.showResourcesConvertDialog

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

- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._request (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._convert (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectCooldown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsHintVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsResourcesTabOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectCooldown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsHintVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsResourcesTabOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isSyncing (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.status (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._convert (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._ResourcesConvertPopover__getConfirmator (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover — INHERITS → holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:26Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 164 relationships.
