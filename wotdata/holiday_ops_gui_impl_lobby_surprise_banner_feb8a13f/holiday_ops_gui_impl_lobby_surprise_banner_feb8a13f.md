# holiday_ops.gui.impl.lobby.surprise_banner runtime API

- Module: holiday_ops.gui.impl.lobby.surprise_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:09Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.surprise_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HOSurpriseBannerTooltip", 
    "IEventsService", 
    "IHolidayOpsController", 
    "R", 
    "SURPRISE_ENTRY_POINT", 
    "SYS_MESSAGE_TYPE", 
    "StandardEventBanner", 
    "SurpriseBanner", 
    "SystemMessages", 
    "Waiting", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "isSurpriseBannerAvailable", 
    "registerBannerEntryPointValidator", 
    "registerSurpriseBanner", 
    "showSurpriseGiftWindow"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState"
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip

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

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip"
}

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SURPRISE_ENTRY_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_SurpriseBanner__eventsService", 
    "_SurpriseBanner__hoController", 
    "_SurpriseBanner__onChatMessageReceived", 
    "_SurpriseBanner__onUpdate", 
    "_SurpriseBanner__response", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onChatMessageReceived

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__response

- Kind: method
- Signature: (self, code, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

### holiday_ops.gui.impl.lobby.surprise_banner.isSurpriseBannerAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.surprise_banner.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.surprise_banner.registerSurpriseBanner

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.surprise_banner.showSurpriseGiftWindow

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

- holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.isMode (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerText (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.title (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onChatMessageReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__response (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onDisappear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.bannerState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.borderColor (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventEndDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventStartDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.introDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.timerValue (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting._Waiting__getWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.cancelCallback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.close (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getSuspendedWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaitingView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isOpened (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isResumeLocked (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.resume (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.show (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.snapshort (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — DECLARES_METHOD → holiday_ops.gui.impl.lobby.surprise_banner.Waiting.suspend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:09Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 129 relationships.
